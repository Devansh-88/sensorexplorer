import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from hello_ui import Ui_MainWindow
import m1_rc


def main():
    app = QApplication(sys.argv)
    window = QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(window)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
