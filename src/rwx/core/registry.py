from fnmatch import fnmatch
from pathlib import Path
import importlib

from PySide6.QtCore import QUrl

from rwx.modules import BASE_DIR, BASE_MODULE, load
from rwx.base import AbstractViewer

class ViewerRegistry:
    def __init__(self, app):
        self.modules = []
        self.app = app

    def load_builtins(self):
        modules = load(self.app)
        print(modules)
        for module in modules:
            folder = BASE_DIR / module["id"]
            self.modules.append({
                **module,
                "ext": module.get("ext", []),
                "mime": module.get("mime", []),
                "qml": QUrl.fromLocalFile(str(folder / module["qml"])),
                "module": f"{BASE_MODULE}.{module['id']}.{module['module']}",
            })

    def load_plugins(self):
        ...

    def find_modules(self, mime_types: list[str], filename: str = ""):
        print("load file", filename, mime_types)
        name = filename.lower()
        modules = []

        # TODO: Get better algorithm for choosing modules
        for module in self.modules:
            for mime in mime_types:
                if mime in module["mime"]:
                    modules.append(module)
                    break

            for ext in module["ext"]:
                if fnmatch(name, ext):
                    modules.append(module)
                    break

        return modules

    def create_controller(self, module_info, file_info, parent):
        module = importlib.import_module(module_info["module"])
        cls = getattr(module, module_info["class"])
        if not issubclass(cls, AbstractViewer):
            raise TypeError(f"{module_info['class']} must extend AbstractViewer")
        return cls(file_info, parent)
