"""Launch the WorkForge Studio desktop window."""

import sys

from PySide6.QtWidgets import QApplication, QMainWindow


def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("WorkForge Studio")

    window = QMainWindow()
    window.setWindowTitle(app.applicationName())
    window.resize(960, 600)
    window.show()

    return app.exec()
