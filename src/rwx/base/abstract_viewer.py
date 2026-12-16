from pathlib import Path

from PySide6.QtCore import QObject, Property, Signal, QUrl

from rwx.core import FileInfo
from rwx.utils import validate_path


class AbstractViewer(QObject):
    errorChanged = Signal()
    loadingChanged = Signal()

    def __init__(self, file_info: FileInfo, parent):
        super().__init__(parent)
        self.mInfo = file_info
        self.mPath = file_info.path

        self.mLoading = False
        self.mError = ""

    @Property(bool, notify=errorChanged)
    def error(self):
        return self.mError

    @Property(QObject, constant=True)
    def info(self):
        return self.mInfo

    @Property(bool, notify=loadingChanged)
    def loading(self):
        return self.mLoading

    def set_error(self, error):
        if self.mError == error:
            return

        self.mError = error
        self.errorChanged.emit()

    def set_loading(self, laoding):
        if self.mLoading == loading:
            return

        self.mLoading = laoding
        self.loadingChanged.emit()
