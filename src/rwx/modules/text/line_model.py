from PySide6.QtCore import QAbstractListModel, QModelIndex, Qt


class LineModel(QAbstractListModel):
    ContentLineRole = Qt.UserRole + 1

    def __init__(self, parent=None):
        super().__init__(parent)
        self.mLines: list[str] = []

    def rowCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self.mLines)

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid() or not (0 <= index.row() < len(self.mLines)):
            return None

        if role in (self.ContentLineRole, Qt.DisplayRole):
            return self.mLines[index.row()]
        return None

    def roleNames(self):
        return {
            self.ContentLineRole: b"contentLine",
        }

    def setLines(self, lines):
        print("set lines")
        self.beginResetModel()
        self.mLines = lines
        self.endResetModel()
