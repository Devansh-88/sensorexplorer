import sys
from models import create_user_table
import logpage
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox
from PySide6.QtCore import Qt
from register import Ui_RegisterWindow
from auth_controller import register_user

create_user_table()

class RegisterPage(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_RegisterWindow()
        self.ui.setupUi(self)
        self.setAttribute(Qt.WA_StyledBackground, True)

       
        self.ui.registerButton.clicked.connect(self.handle_register)
        self.ui.other_opt.clicked.connect(self.handle_otheropts) 
        self.ui.other_opt_2.clicked.connect(self.handle_otheropts)
        self.ui.other_opt_3.clicked.connect(self.handle_otheropts)

        
        self.setWindowTitle("Sensor Explorer - Register")

    def handle_register(self):
        username = self.ui.usernameLineEdit.text()
        email = self.ui.emailLineEdit.text()
        password = self.ui.passwordLineEdit.text()
        confirm_password = self.ui.confirmpasswordLineEdit.text()

        if not username or not email or not password or not confirm_password:
            QMessageBox.warning(self, "Input Error", "All fields are required.")
            return

        if password != confirm_password:
            QMessageBox.warning(self, "Input Error", "Passwords do not match.")
            return

        if register_user(username, email, password):
            QMessageBox.information(self, "Registration Successful", "You have been registered successfully!")
            self.login_window = logpage.LoginPage()
            self.login_window.show()
            self.close()


    def handle_otheropts(self):
        QMessageBox.information(self, "Other Options", "Other options functionality not implemented yet.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RegisterPage()
    window.show()
    sys.exit(app.exec())