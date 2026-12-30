from PySide6.QtCore import Property, Signal, QAbstractListModel, QModelIndex, Qt


class LineModel(QAbstractListModel):
    ContentLineRole = Qt.UserRole + 1

    maxLengthChanged = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.mLines: list[str] = []
        self.mMaxLength = 0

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

    @Property(int, notify=maxLengthChanged)
    def maxLength(self):
        return self.mMaxLength

    def setLines(self, lines):
        self.beginResetModel()

        self.mLines = lines
        self.mMaxLength = max(map(len, lines), default=0)
        print(len(self.mLines))

        self.endResetModel()
