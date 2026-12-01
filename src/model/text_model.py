import codecs
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import (
    QObject, Property, Slot, Signal, QUrl, QRunnable, QThreadPool)

from src.fileinfo import FileInfo


MAX_BYTES = 2 * 1024 * 1024


class TextModel(QObject):
    contentChanged = Signal()
    encodingChanged = Signal()
    lineBreakChanged = Signal()
    truncatedChanged = Signal()

    errorChanged = Signal()
    loadingChanged = Signal()

    _done = Signal(int, object, str)

    def __init__(self, path: str | Path | QUrl):
        super().__init__()
        self._token = -1
        self._loading = False
        self._error = ""
        self._info = FileInfo(path, self)
        self._content = TextContent("", "", "\n", False)
        self._done.connect(self._updateContent)

    @Property(str, notify=contentChanged)
    def content(self):
        return self._content.text

    @Property(str, notify=encodingChanged)
    def encoding(self):
        return self._content.encoding

    @Property(bool, notify=errorChanged)
    def error(self):
        return self._error

    @Property(str, constant=True)
    def fileName(self):
        return self._info.name

    @Property(QObject, constant=True)
    def info(self):
        return self._info

    @Property(str, notify=lineBreakChanged)
    def lineBreak(self):
        return {
            "\r\n": "CRLF",
            "\r": "CR",
            "\n": "LF",
        }[self._content.line_break]

    @Property(bool, notify=loadingChanged)
    def loading(self):
        return self._loading

    @Property(bool, notify=truncatedChanged)
    def truncated(self):
        return self._content.truncated

    @Slot()
    def load(self):
        print(f"[text][py] loading file {self._info.path}")
        self._token += 1
        self._set_loading(True)
        self._set_error("")

        task = ReadTextTask(self._token, self._info.path, self._done)
        QThreadPool.globalInstance().start(task)

    @Slot(int, object, str)
    def _updateContent(self, token, content, error):
        print(f"[text][py] file loaded: {'error' if error else 'success'}")
        if token != self._token:
            return

        self._set_error(error)
        self._set_content(content)
        self._set_loading(False)

    def _set_content(self, content):
        self._content = content
        self.contentChanged.emit()
        self.encodingChanged.emit()
        self.lineBreakChanged.emit()
        self.truncatedChanged.emit()

    def _set_error(self, error: str):
        if error == self._error:
            return

        self._error = error
        self.errorChanged.emit()

    def _set_loading(self, loading: bool):
        if loading == self._loading:
            return

        self._loading = loading
        self.loadingChanged.emit()


class ReadTextTask(QRunnable):
    def __init__(self, token: int, path: str, done_signal: Signal):
        super().__init__()
        self._token = token
        self._path = path
        self._doneSignal = done_signal

    def run(self):
        try:
            content = read_text(self._path)
        except Exception as error:
            self._doneSignal.emit(self._token, TextContent("", "", "\n", False), str(error))
        else:
            self._doneSignal.emit(self._token, content, "")


@dataclass(frozen=True)
class TextContent:
    text: str
    encoding: str
    line_break: str
    truncated: bool


def decode_bytes(raw: bytes, final: bool = True) -> tuple[str, str]:
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        decoder = codecs.getincrementaldecoder("utf-16")(errors="replace")
        return decoder.decode(raw, final=final), "utf-16"
    if raw.startswith(b"\xef\xbb\xbf"):
        decoder = codecs.getincrementaldecoder("utf-8-sig")(errors="replace")
        return decoder.decode(raw, final=final), "utf-8 (BOM)"

    try:
        decoder = codecs.getincrementaldecoder("utf-8")()
        return decoder.decode(raw, final=final), "utf-8"
    except UnicodeEncodeError:
        pass

    try:
        return raw.decode("cp1252"), "cp1252"
    except UnicodeDecodeError:
        return raw.decode("utf-8", errors="replace"), "utf-8 (lossy)"


def detect_line_break(text: str) -> str:
    if "\r\n" in text:
        return "\r\n"
    if "\r" in text and "\n" not in text:
        return "\r"
    return "\n"


def read_text(path: str, max_bytes: int = MAX_BYTES) -> TextContent:
    with open(path, "rb") as file:
        raw = file.read(max_bytes + 1)

    truncated = len(raw) > max_bytes
    raw = raw[:max_bytes]

    text, encoding = decode_bytes(raw, final=not truncated)
    line_break = detect_line_break(text)
    return TextContent(text, encoding, line_break, truncated)
