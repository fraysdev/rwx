import sys
from pathlib import Path

from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

from src.model.text_model import TextModel

def main():
    app = QGuiApplication(sys.argv)
    app.setApplicationName("rwx")

    model = TextModel(sys.argv[1])

    engine = QQmlApplicationEngine()
    engine.setInitialProperties({ "model": model })
    engine.load(Path(__file__).resolve().parent / "ui" / "main.qml")
    if not engine.rootObjects():
        sys.exit(-1)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
