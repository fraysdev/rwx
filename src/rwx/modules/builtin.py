from pathlib import Path

BASE_MODULE = "rwx.modules"
BASE_DIR = Path(__file__).parent

BUILTIN_MODULES = [
    {
        "id": "image",
        "name": "Image Viewer",
        "mime": [ "image/png", "image/jpeg" ],
        "module": "image_viewer",
        "class": "ImageViewer",
        "qml": "ImageViewer.qml",
    },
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
    #     "mime": [ "application/octet-steam" ],
    #     "module": "binary_viewer",
    #     "class": "BinaryViewer",
    #     "qml": "BinaryViewer.qml",
    # },
]
