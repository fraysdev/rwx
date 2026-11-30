from pathlib import Path

from PySide6.QtCore import QObject, Property, Signal, Slot, QUrl


class FileModel(QObject):
    def __init__(self, path: str | QUrl | Path):
        super().__init__()
        self._file

        if type(path) is str:

