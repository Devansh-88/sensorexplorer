import sys
import regpage
from PySide6.QtWidgets import QApplication, QWidget, QMessageBox, QLabel
from PySide6.QtCore import Qt, QTimer
from login import Ui_LoginWindow


    

class LoginPage(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_LoginWindow()
        self.ui.setupUi(self)
        self.setAttribute(Qt.WA_StyledBackground, True)
        # self.showFullScreen()




        # Connect signals
        self.ui.loginButton.clicked.connect(self.handle_login)
        self.ui.registerButton.clicked.connect(self.handle_register)
        self.ui.forgotLabel.linkActivated.connect(self.handle_forgot_password)
        self.ui.other_opt.clicked.connect(self.handle_otheropts) 
        self.ui.other_opt_2.clicked.connect(self.handle_otheropts) 
        self.ui.other_opt_3.clicked.connect(self.handle_otheropts) 

        # Set window properties
        self.setWindowTitle("Sensor Explorer - Login")

    def handle_login(self):
        username = self.ui.usernameLineEdit.text()
        password = self.ui.passwordLineEdit.text()



        if username and password:
            if username == "admin" and password == "password":  
                QMessageBox.information(self, "Login Successful", "Welcome to Sensor Explorer!")
                
                self.close()
            else:
                QMessageBox.warning(self, "Login Failed", "Invalid username or password.")
        else:
            QMessageBox.warning(self, "Input Error", "Please enter both username and password.")

    def handle_register(self):
        self.register_window = regpage.RegisterPage()
        self.register_window.show()
        self.close()

    def handle_forgot_password(self):
        QMessageBox.information(self, "Forgot Password", "Password reset functionality not implemented yet.")

    def handle_otheropts(self):
        QMessageBox.information(self, "Other Options", "Other options functionality not implemented yet.")  
        
              

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginPage()
    window.show()
    sys.exit(app.exec())
