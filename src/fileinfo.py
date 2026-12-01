from pathlib import Path

from PySide6.QtCore import (
    QObject, Property, Slot, Signal, QUrl,
    QDateTime, QFileInfo, QMimeDatabase, QMimeType)


class FileInfo(QObject):
    """
    FileInfo provides informations related to file, including all properties like
    file name, type, time creation and modification, original path, permission,
    and so on. It also provides mime type classification for accurate file type
    classification.

    Internally, FileInfo wrapped QFileInfo and QMimeType into one QObject class.
    """
    _mimeDb = QMimeDatabase()

    def __init__(self, path: str | Path | QUrl, parent: QObject | None = None):
        super().__init__(parent)

        if isinstance(path, QUrl):
            if not path.isLocalFile():
                raise ValueError(f"not a local URL: {path.toString()}")
            path_str = path.toLocalFile()
        elif isinstance(path, Path):
            path_str = str(path)
        elif isinstance(path, str):
            path_str = path
        else:
            raise ValueError(f"unsupported value type: {type(path).__name__}")

        self._fileInfo = QFileInfo(path_str)
        if not self._fileInfo.isFile():
            raise ValueError(f"not an existing file: {path_str}")

        self._fileInfo.setCaching(True)
        self._mimeType = self._mimeDb.mimeTypeForFile(self._fileInfo)

    @Property(bool, constant=True)
    def exists(self):
        return self._fileInfo.exists()

    @Property(bool, constant=True)
    def isTextFile(self):
        return "text/plain" in self.mimeTypes

    @Property(str, constant=True)
    def mimeType(self):
        return self._mimeType.name()

    @Property("QVariantList", constant=True)
    def mimeTypes(self):
        return [self._mimeType.name(), *self._mimeType.allAncestors()]

    @Property(str, constant=True)
    def name(self):
        return self._fileInfo.fileName()

    @Property(str, constant=True)
    def path(self):
        return self._fileInfo.filePath()

    @Property(str, constant=True)
    def formattedSize(self):
        thousands = ["", "K", "M", "G", "T", "P"]
        size = self._fileInfo.size()
        th = 0

        while size >= 1024:
            th += 1
            size /= 1024

        return f"{size:.2f} {thousands[th]}B"

    @Property("qlonglong", constant=True)
    def size(self):
        return self._fileInfo.size()

    @Property(QDateTime, constant=True)
    def timeCreated(self):
        return self._fileInfo.birthTime()

    @Property(QDateTime, constant=True)
    def timeLastModified(self):
        return self._fileInfo.lastModified()

    @Property(QDateTime, constant=True)
    def timeLastRead(self):
        return self._fileInfo.lastRead()
