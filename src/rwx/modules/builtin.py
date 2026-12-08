from pathlib import Path

BASE_MODULE = "rwx.modules"
BASE_DIR = Path(__file__).parent

BUILTIN_MODULES = [
    {
        "id": "text",
        "name": "Text Viewer",
        "mime": [ "text/plain" ],
        "module": "text_viewer",
        "class": "TextViewer",
        "qml": "TextViewer.qml",
    },
    # {
    #     "id": "binary",
    #     "name": "Binary Viewer",
    #     "mime": [ "application/octet_steam" ],
    #     "module": "binary_viewer",
    #     "qml": "BinaryViewer.qml",
    # },
]
