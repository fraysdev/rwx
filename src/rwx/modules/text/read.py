from pathlib import Path
from PySide6.QtCore import QObject, Signal, QRunnable

from .utils import read_text, split_lines


class FileReadWorker(QRunnable):
    def __init__(self, path, signal):
        super().__init__()
        self.mPath = path
        self.signal = signal

    def run(self):
        try:
            text = read_text(self.mPath)
            lines = split_lines(text)
        except OSError as error:
            self.signal.emit("", [], str(error))
        else:
            self.signal.emit(text, lines, "")
