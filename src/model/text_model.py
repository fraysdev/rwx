import codecs
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import (
    QObject, Property, Slot, Signal, QUrl, QRunnable, QThreadPool,
    QAbstractListModel, QByteArray, QModelIndex, Qt)

from src.fileinfo import FileInfo


MAX_BYTES = 2 * 1024 * 1024


class TextModel(QObject):
    contentChanged = Signal()
    contentLinesChanged = Signal()
    encodingChanged = Signal()
    lineBreakChanged = Signal()
    truncatedChanged = Signal()

    errorChanged = Signal()
    loadingChanged = Signal()

    mDone = Signal(int, object, list, str)

    def __init__(self, path: str | Path | QUrl):
        super().__init__()
        self.mToken = -1
        self.mLoading = False
        self.mError = ""
        self.mInfo = FileInfo(path, self)
        self.mContent = TextContent("", "", "\n", False)
        self.mLines = LineModel()
        self.mDone.connect(self.updateContent)

    @Property(str, notify=contentChanged)
    def content(self):
        return self.mContent.text

    @Property(QObject, notify=contentLinesChanged)
    def contentLines(self):
        return self.mLines

    @Property(str, notify=encodingChanged)
    def encoding(self):
        return self.mContent.encoding

    @Property(bool, notify=errorChanged)
    def error(self):
        return self.mError

    @Property(str, constant=True)
    def fileName(self):
        return self.mInfo.name

    @Property(QObject, constant=True)
    def info(self):
        return self.mInfo

    @Property(str, notify=lineBreakChanged)
    def lineBreak(self):
        return {
            "\r\n": "CRLF",
            "\r": "CR",
            "\n": "LF",
        }[self.mContent.line_break]

    @Property(bool, notify=loadingChanged)
    def loading(self):
        return self.mLoading

    @Property(bool, notify=truncatedChanged)
    def truncated(self):
        return self.mContent.truncated

    @Slot()
    def load(self):
        print(f"[text][py] loading file {self.mInfo.path}")
        self.mToken += 1
        self.set_loading(True)
        self.set_error("")

        task = ReadTextTask(self.mToken, self.mInfo.path, self.mDone)
        QThreadPool.globalInstance().start(task)

    @Slot(int, object, list, str)
    def updateContent(self, token, content, lines, error):
        print(f"[text][py] file loaded: {'error' if error else 'success'}")
        if token != self.mToken:
            return

        self.set_error(error)
        self.set_content(content, lines)
        self.set_loading(False)

    def set_content(self, content, lines):
        self.mContent = content
        self.mLines.set_lines(lines)

        self.contentChanged.emit()
        self.contentLinesChanged.emit()
        self.encodingChanged.emit()
        self.lineBreakChanged.emit()
        self.truncatedChanged.emit()

    def set_error(self, error: str):
        if error == self.mError:
            return

        self.mError = error
        self.errorChanged.emit()

    def set_loading(self, loading: bool):
        if loading == self.mLoading:
            return

        self.mLoading = loading
        self.loadingChanged.emit()


class LineModel(QAbstractListModel):
    TextRole = Qt.ItemDataRole.UserRole + 1

    def __init__(self, parent=None):
        super().__init__(parent)
        self.mLines: list[str] = []

    def rowCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self.mLines)

    def data(self, index, role=Qt.ItemDataRole.DisplayRole):
        if not index.isValid() or not (0 <= index.row() < len(self.mLines)):
            return None
        if role in (self.TextRole, Qt.ItemDataRole.DisplayRole):
            return self.mLines[index.row()]
        return None

    def roleNames(self):
        return { self.TextRole: QByteArray(b"textContent") }

    def set_lines(self, lines: list[str]) -> None:
        self.beginResetModel()
        self.mLines = lines
        self.endResetModel()


class ReadTextTask(QRunnable):
    def __init__(self, token: int, path: str, done_signal: Signal):
        super().__init__()
        self.mToken = token
        self.mPath = path
        self.mDoneSignal = done_signal

    def run(self):
        try:
            content = read_text(self.mPath)
            lines = split_lines(content.text)
        except Exception as error:
            self.mDoneSignal.emit(
                self.mToken,
                TextContent("", "", "\n", False),
                [""],
                str(error))
        else:
            self.mDoneSignal.emit(self.mToken, content, lines, "")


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


def split_lines(text: str) -> list[str]:
    return text.split("\n")
