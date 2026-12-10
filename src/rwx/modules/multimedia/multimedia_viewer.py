from PySide6.QtCore import Property, Signal, QUrl

from rwx.base import AbstractViewer
from rwx.core import FileInfo

class MultimediaViewer(AbstractViewer):
    sourceChanged = Signal()

    def __init__(self, file_info: FileInfo, parent):
        super().__init__(file_info, parent)

    @Property(QUrl, notify=sourceChanged)
    def source(self):
        return QUrl.fromLocalFile(self.mInfo.path)
