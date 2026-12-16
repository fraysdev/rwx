from PySide6.QtCore import (
    QObject, Property, Slot, Signal, QAbstractListModel, QThreadPool)

from rwx.base import AbstractViewer
from rwx.core import FileInfo
from .read import FileReadWorker
from .line_model import LineModel

class TextViewer(AbstractViewer):
    contentChanged = Signal()
    contentLinesChanged = Signal()

    signalContentUpdate = Signal(str, list, str)

    def __init__(self, file_info: FileInfo, parent):
        super().__init__(file_info, parent)
        self.mContent = ""
        self.mContentLines = LineModel()

        self.signalContentUpdate.connect(self.updateContent)

    @Property(str, notify=contentChanged)
    def content(self):
        return self.mContent

    @Property(QObject, notify=contentLinesChanged)
    def contentLines(self):
        return self.mContentLines

    @Slot()
    def load(self):
        self.mJob = FileReadWorker(self.info.path, self.signalContentUpdate)
        self.set_loading(True)
        QThreadPool.globalInstance().start(self.mJob)

    @Slot(str, list, str)
    def updateContent(self, content, lines, error):
        self.mContent = content
        self.contentChanged.emit()

        self.mContentLines.setLines(lines)
        self.contentLinesChanged.emit()

        self.set_error(error)
        self.set_loading(False)
