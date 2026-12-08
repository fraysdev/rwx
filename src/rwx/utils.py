from pathlib import Path

from PySide6.QtCore import QUrl

def validate_path(path):
    if isinstance(path, QUrl):
        if not path.isLocalFile():
            raise ValueError(f"not a local URL: {path.toString()}")
        return path.toLocalFile()
    elif isinstance(path, Path):
        return str(path)
    elif isinstance(path, str):
        return path

    raise ValueError(f"unsupported value type: {type(path).__name__}")
