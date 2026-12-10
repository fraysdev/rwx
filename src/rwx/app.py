import sys
from pathlib import Path

from PySide6.QtCore import QObject, QMimeDatabase
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

# from rwx.viewers.text.text_viewer import TextModel
from rwx.cli import initiate_cli
from rwx.core import FileInfo, ViewerRegistry


class Application(QObject):
    def __init__(self):
        super().__init__()
        self.args, qt_args = initiate_cli()

        self.app = QGuiApplication(qt_args)
        self.app.setApplicationName("rwx")
        self.app.setApplicationVersion("0.1.0")
        self.app.setOrganizationName("frays")
        self.app.setOrganizationDomain("frays.dev")
        self.app.setDesktopFileName("rwx")
        self.engine = QQmlApplicationEngine()

        self.registry = ViewerRegistry(self.app)

    def run(self):
        print("run")
        self.registry.load_builtins()
        self.registry.load_plugins()

        info = FileInfo(self.args.file, self)
        modules = self.registry.find_modules(info.mimeTypes, info.name)
        controller = self.registry.create_controller(modules[0], info, self)

        self.engine.setInitialProperties({
            "controller": controller,
            "info": info,
            "qml": modules[0]["qml"],
        })
        self.engine.addImportPath(str(Path(__file__).parent / "ui"))
        self.engine.load(Path(__file__).resolve().parent / "ui" / "main.qml")
        if not self.engine.rootObjects():
            return -1

        return self.app.exec()
