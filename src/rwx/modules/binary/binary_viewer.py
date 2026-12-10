from PySide6.QtCore import Property, Signal, QUrl, QObject

from rwx.base import AbstractViewer
from rwx.core import FileInfo
from .hex_model import HexModel

class BinaryViewer(AbstractViewer):
    sourceChanged = Signal()
    rawBytesChanged  = Signal()

    def __init__(self, file_info: FileInfo, parent):
        super().__init__(file_info, parent)
        self.mRawBytes = HexModel()
        self.mRawBytes.load(file_info.path)

    @Property(QUrl, notify=sourceChanged)
    def source(self):
        return QUrl.fromLocalFile(self.mInfo.path)

    @Property(QObject, notify=rawBytesChanged)
    def rawBytes(self):
        return self.mRawBytes
