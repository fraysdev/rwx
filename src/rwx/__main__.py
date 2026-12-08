import sys

from .app import Application

def main():
    app = Application()
    sys.exit(app.run())

main()
