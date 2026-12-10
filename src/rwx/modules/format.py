import sys

from PySide6.QtCore import QCoreApplication
from PySide6.QtGui import QImageReader, QGuiApplication
from PySide6.QtMultimedia import QMediaFormat


def supported_image_formats() -> list[list[str], list[str]]:
    mimes = [
        bytes(m).decode()
        for m in QImageReader.supportedMimeTypes()]
    exts = [
        format_ext_fnmatch(bytes(e).decode())
        for e in QImageReader.supportedImageFormats()]

    return mimes, exts


def supported_video_formats(app: QGuiApplication) -> list[list[str], list[str]]:
    mimes = []
    exts = []

    for f in QMediaFormat().supportedFileFormats(QMediaFormat.ConversionMode.Decode):
        mime = QMediaFormat(f).mimeType()
        mimes.append(mime.name())
        exts.extend([format_ext_fnmatch(e) for e in mime.suffixes()])

    return mimes, exts


def format_ext_fnmatch(ext):
    return f"*.{ext}"
