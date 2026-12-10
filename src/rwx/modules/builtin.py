from pathlib import Path

from .format import (
    supported_video_formats,
    supported_image_formats,
)

BASE_MODULE = "rwx.modules"
BASE_DIR = Path(__file__).parent

# IMAGE_MIMES, IMAGE_EXTS = supported_image_formats()
# VIDEO_MIMES, VIDEO_EXTS = supported_video_formats()

# BUILTIN_MODULES = [
#     {
#         "id": "multimedia",
#         "name": "Multimedia Viewer",
#         "mime": VIDEO_MIMES,
#         "ext": VIDEO_EXTS,
#         "module": "multimedia_viewer",
#         "class": "MultimediaViewer",
#         "qml": "MultimediaViewer.qml",
#     },
#     {
#         "id": "image",
#         "name": "Image Viewer",
#         "mime": IMAGE_MIMES,
#         "ext": IMAGE_EXTS,
#         "module": "image_viewer",
#         "class": "ImageViewer",
#         "qml": "ImageViewer.qml",
#     },
#     {
#         "id": "text",
#         "name": "Text Viewer",
#         "mime": [ "text/plain" ],
#         "module": "text_viewer",
#         "class": "TextViewer",
#         "qml": "TextViewer.qml",
#     },
#     # {
#     #     "id": "binary",
#     #     "name": "Binary Viewer",
#     #     "mime": [ "application/octet-steam" ],
#     #     "module": "binary_viewer",
#     #     "class": "BinaryViewer",
#     #     "qml": "BinaryViewer.qml",
#     # },
# ]

def load(app):
    IMAGE_MIMES, IMAGE_EXTS = supported_image_formats()
    VIDEO_MIMES, VIDEO_EXTS = supported_video_formats(app)

    return [
        {
            "id": "document",
            "name": "Document Viewer",
            "mime": [ "application/pdf" ],
            "ext": [ "*.pdf" ],
            "module": "document_viewer",
            "class": "DocumentViewer",
            "qml": "DocumentViewer.qml",
        },
        {
            "id": "multimedia",
            "name": "Multimedia Viewer",
            "mime": VIDEO_MIMES,
            "ext": VIDEO_EXTS,
            "module": "multimedia_viewer",
            "class": "MultimediaViewer",
            "qml": "MultimediaViewer.qml",
        },
        {
            "id": "image",
            "name": "Image Viewer",
            "mime": IMAGE_MIMES,
            "ext": IMAGE_EXTS,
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
        {
            "id": "binary",
            "name": "Binary Viewer",
            "mime": [ "application/octet-stream" ],
            "module": "binary_viewer",
            "class": "BinaryViewer",
            "qml": "BinaryViewer.qml",
        },
    ]
