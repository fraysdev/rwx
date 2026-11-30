import codecs
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import (
    QObject, Property, Slot, Signal, QUrl)

from src.fileinfo import FileInfo


MAX_BYTES = 2 * 1024 * 1024


class TextModel(QObject):
    contentChanged = Signal()
    encodingChanged = Signal()
    lineBreakChanged = Signal()
    truncatedChanged = Signal()

    def __init__(self, path: str | Path | QUrl):
        super().__init__()
        self._info = FileInfo(path, self)
        self._content = read_text(self._info.path)

    @Property(str, notify=contentChanged)
    def content(self):
        return self._content.text

    @Property(str, notify=encodingChanged)
    def encoding(self):
        return self._content.encoding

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

    @Property(bool, notify=truncatedChanged)
    def truncated(self):
        return self._content.truncated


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
