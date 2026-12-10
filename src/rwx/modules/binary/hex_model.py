from dataclasses import dataclass

from PySide6.QtCore import Slot, QAbstractListModel, QModelIndex, Qt


BYTES_PER_ROW = 16


class HexModel(QAbstractListModel):
    OffsetRole = Qt.UserRole + 1
    HexRole    = Qt.UserRole + 2
    AsciiRole  = Qt.UserRole + 3

    def __init__(self, parent=None):
        super().__init__(parent)
        self.mFile = None
        self.mSize = 0

    def rowCount(self, parent=QModelIndex()):
        if parent.isValid(): return 0
        return (self.mSize + BYTES_PER_ROW - 1) // BYTES_PER_ROW

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid() or self.mFile is None:
            return None

        row = read_bytes(self.mFile, index.row())
        if role == self.OffsetRole:
            return row.offset_byte
        if role == self.HexRole:
            return row.hex_bytes
        if role == self.AsciiRole:
            return row.ascii_bytes
        return None

    def roleNames(self):
        return {
            self.OffsetRole: b"offset",
            self.HexRole: b"hexBytes",
            self.AsciiRole: b"asciiBytes",
        }

    @Slot(str, result=int)
    def offsetRow(self, text) -> int:
        try:
            offset = int(text.strip(), 16)
        except ValueError:
            return -1

        if offset < 0 or offset >= self.mSize:
            return -1
        return offset // BYTES_PER_ROW

    def load(self, path):
        self.beginResetModel()

        if self.mFile:
            self.mFile.close()

        self.mFile = open(path, "rb")
        self.mFile.seek(0, 2)
        self.mSize = self.mFile.tell()

        self.endResetModel()

    def close(self):
        self.beginResetModel()

        if self.mFile:
            self.mFile.close()
            self.mFile = None

        self.mSize = 0

        self.endResetModel()


@dataclass
class HexRow:
    data: bytes
    offset: int

    @property
    def offset_byte(self) -> str:
        return f"{self.offset:08x}"

    @property
    def hex_bytes(self) -> list[str]:
        return [f"{byte:02x}" for byte in self.data]

    @property
    def ascii_bytes(self) -> list[str]:
        return [chr(byte) if 0x20 <= byte <= 0x7E else "."
                for byte in self.data]


def read_bytes(file, offset) -> HexRow:
    offset *= BYTES_PER_ROW
    file.seek(offset)
    return HexRow(file.read(BYTES_PER_ROW), offset)
