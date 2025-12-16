from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)
import resource

class Ui_LoginWindow(object):
    def setupUi(self, LoginWindow):
        if not LoginWindow.objectName():
            LoginWindow.setObjectName(u"LoginWindow")
        LoginWindow.resize(960, 540)
        LoginWindow.setStyleSheet(u"QWidget#LoginWindow {  \n"
"	background-image: url(':/images/bg_image.png');\n"
"}\n"
"QWidget#card { border-top: 2px solid rgba(0, 255, 136, 50);\n"
"border-bottom: 2px solid rgba(0, 255, 136, 50);\n"
"border-right: 2px solid rgba(0, 255, 136, 50);\n"
"border-top-right-radius: 20px;\n"
"border-bottom-right-radius: 20px;\n"
"background-color: rgba(255, 255, 255, 30); }\n"
"QWidget#InfoText { border-top: 2px solid rgba(0, 255, 136, 50);\n"
"border-bottom: 2px solid rgba(0, 255, 136, 50);\n"
"border-left: 2px solid rgba(0, 255, 136, 50);\n"
"border-top-left-radius: 20px;\n"
"border-bottom-left-radius: 20px;\n"
"background-color: rgba(255, 255, 255, 30); }\n"
"QLabel#logoLabel { font-size: 25pt; font-weight: 700; margin-top:8px; }\n"
"QLabel { font-size: 10pt; }\n"
"QLineEdit { padding: 8px; border: 1px solid #00ff88 ; border-radius: 8px; min-height: 34px;color: #d6d6d6;background-color:rgba(0, 0, 0, 100); }\n"
"\n"
"QPushButton#loginButton { padding: 8px; border-r"
                        "adius: 8px; background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #346cff, stop:1 #00c2ff); color: white; font-weight: 700; min-height:40px; }\n"
"QPushButton#registerButton { padding: 6px; border-radius: 8px; background: transparent; border: 1px solid #e2e8f0; min-height:38px; }\n"
"QCheckBox { margin-top: 6px; }\n"
"QLabel#forgotLabel { color: #00ff88; text-decoration: underline; }\n"
"")
        self.outerLayout = QVBoxLayout(LoginWindow)
        self.outerLayout.setSpacing(0)
        self.outerLayout.setObjectName(u"outerLayout")
        self.topSpacer = QSpacerItem(20, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)

        self.outerLayout.addItem(self.topSpacer)

        self.centerLayout = QHBoxLayout()
        self.centerLayout.setSpacing(0)
        self.centerLayout.setObjectName(u"centerLayout")
        self.leftStretch = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.centerLayout.addItem(self.leftStretch)

        self.InfoText = QWidget(LoginWindow)
        self.InfoText.setObjectName(u"InfoText")
        self.InfoText.setAutoFillBackground(False)
        self.verticalLayout = QVBoxLayout(self.InfoText)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer_8 = QSpacerItem(20, 15, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_8)

        self.label = QLabel(self.InfoText)
        self.label.setObjectName(u"label")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        font = QFont()
        font.setPointSize(35)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setStyleSheet(u"background:none;\n"
"border:none;\n"
"color:#d6d6d6;\n"
" font-size: 35pt; \n"
"font-weight: 700; \n"
"margin-top:8px;")
        self.label.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.label.setWordWrap(True)

        self.verticalLayout.addWidget(self.label)

        self.introLabel = QLabel(self.InfoText)
        self.introLabel.setObjectName(u"introLabel")
        font1 = QFont()
        font1.setPointSize(15)
        font1.setBold(False)
        self.introLabel.setFont(font1)
        self.introLabel.setStyleSheet(u"background:none;\n"
"border:none;\n"
"color:#d6d6d6;\n"
" font-size: 15pt; \n"
"font-weight: 300; \n"
"margin-top:8px;")
        self.introLabel.setTextFormat(Qt.PlainText)
        self.introLabel.setScaledContents(False)
        self.introLabel.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.introLabel.setWordWrap(True)

        self.verticalLayout.addWidget(self.introLabel)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_6)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(3, 1)

        self.centerLayout.addWidget(self.InfoText)

        self.card = QWidget(LoginWindow)
        self.card.setObjectName(u"card")
        sizePolicy.setHeightForWidth(self.card.sizePolicy().hasHeightForWidth())
        self.card.setSizePolicy(sizePolicy)
        self.card.setStyleSheet(u"")
        self.cardLayout = QVBoxLayout(self.card)
        self.cardLayout.setObjectName(u"cardLayout")
        self.verticalSpacer_7 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.cardLayout.addItem(self.verticalSpacer_7)

        self.logoLabel = QLabel(self.card)
        self.logoLabel.setObjectName(u"logoLabel")
        self.logoLabel.setStyleSheet(u"background:none;\n"
"border:none;\n"
"color:#d6d6d6;")
        self.logoLabel.setAlignment(Qt.AlignCenter)

        self.cardLayout.addWidget(self.logoLabel)

        self.verticalSpacer_3 = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.cardLayout.addItem(self.verticalSpacer_3)

        self.formGrid = QGridLayout()
        self.formGrid.setSpacing(12)
        self.formGrid.setObjectName(u"formGrid")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_3)

        self.other_opt_2 = QPushButton(self.card)
        self.other_opt_2.setObjectName(u"other_opt_2")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.other_opt_2.sizePolicy().hasHeightForWidth())
        self.other_opt_2.setSizePolicy(sizePolicy1)
        font2 = QFont()
        font2.setFamilies([u"Social Media Circled"])
        font2.setPointSize(20)
        font2.setKerning(False)
        self.other_opt_2.setFont(font2)
        self.other_opt_2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.other_opt_2.setStyleSheet(u"color:#00e676;\n"
"border:none;\n"
"background:none;")

        self.horizontalLayout_2.addWidget(self.other_opt_2)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)

        self.other_opt_3 = QPushButton(self.card)
        self.other_opt_3.setObjectName(u"other_opt_3")
        sizePolicy1.setHeightForWidth(self.other_opt_3.sizePolicy().hasHeightForWidth())
        self.other_opt_3.setSizePolicy(sizePolicy1)
        font3 = QFont()
        font3.setFamilies([u"Social Media Circled"])
        font3.setPointSize(20)
        self.other_opt_3.setFont(font3)
        self.other_opt_3.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.other_opt_3.setStyleSheet(u"color:#00e676;\n"
"\n"
"border:none;\n"
"background:none;\n"
"")

        self.horizontalLayout_2.addWidget(self.other_opt_3)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_4)

        self.other_opt = QPushButton(self.card)
        self.other_opt.setObjectName(u"other_opt")
        sizePolicy1.setHeightForWidth(self.other_opt.sizePolicy().hasHeightForWidth())
        self.other_opt.setSizePolicy(sizePolicy1)
        self.other_opt.setFont(font3)
        self.other_opt.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.other_opt.setStyleSheet(u"color:#00e676;\n"
"\n"
"border:none;\n"
"background:none;")

        self.horizontalLayout_2.addWidget(self.other_opt)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_5)

        self.horizontalLayout_2.setStretch(0, 1)
        self.horizontalLayout_2.setStretch(2, 1)
        self.horizontalLayout_2.setStretch(4, 1)
        self.horizontalLayout_2.setStretch(6, 1)

        self.formGrid.addLayout(self.horizontalLayout_2, 9, 0, 1, 2)

        self.usernameLineEdit = QLineEdit(self.card)
        self.usernameLineEdit.setObjectName(u"usernameLineEdit")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.usernameLineEdit.sizePolicy().hasHeightForWidth())
        self.usernameLineEdit.setSizePolicy(sizePolicy2)
        self.usernameLineEdit.setClearButtonEnabled(True)

        self.formGrid.addWidget(self.usernameLineEdit, 2, 0, 1, 2)

        self.headLabel = QLabel(self.card)
        self.headLabel.setObjectName(u"headLabel")
        self.headLabel.setStyleSheet(u"background:none;\n"
"color:#d6d6d6;\n"
"border:none;")
        self.headLabel.setAlignment(Qt.AlignCenter)

        self.formGrid.addWidget(self.headLabel, 0, 0, 1, 2)

        self.verticalSpacer_4 = QSpacerItem(20, 15, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_4, 5, 0, 1, 1)

        self.buttonsLayout = QHBoxLayout()
        self.buttonsLayout.setObjectName(u"buttonsLayout")
        self.loginButton = QPushButton(self.card)
        self.loginButton.setObjectName(u"loginButton")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(1)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.loginButton.sizePolicy().hasHeightForWidth())
        self.loginButton.setSizePolicy(sizePolicy3)
        self.loginButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.loginButton.setStyleSheet(u"background-color: #00e676;\n"
"color:balck;")

        self.buttonsLayout.addWidget(self.loginButton)

        self.btnSpacer = QSpacerItem(12, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.buttonsLayout.addItem(self.btnSpacer)

        self.registerButton = QPushButton(self.card)
        self.registerButton.setObjectName(u"registerButton")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.registerButton.sizePolicy().hasHeightForWidth())
        self.registerButton.setSizePolicy(sizePolicy4)
        self.registerButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.registerButton.setStyleSheet(u"background-color:#00e676;")

        self.buttonsLayout.addWidget(self.registerButton)


        self.formGrid.addLayout(self.buttonsLayout, 7, 0, 1, 2)

        self.rememberCheckBox = QCheckBox(self.card)
        self.rememberCheckBox.setObjectName(u"rememberCheckBox")
        self.rememberCheckBox.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.rememberCheckBox.setStyleSheet(u"background:none;\n"
"color:#d6d6d6;")

        self.formGrid.addWidget(self.rememberCheckBox, 6, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer, 3, 0, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_2, 1, 0, 1, 1)

        self.verticalSpacer_5 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_5, 8, 0, 1, 1)

        self.forgotLabel = QLabel(self.card)
        self.forgotLabel.setObjectName(u"forgotLabel")
        self.forgotLabel.setStyleSheet(u"background:none;\n"
"\n"
"")
        self.forgotLabel.setTextFormat(Qt.RichText)
        self.forgotLabel.setAlignment(Qt.AlignRight|Qt.AlignTrailing|Qt.AlignVCenter)
        self.forgotLabel.setOpenExternalLinks(False)

        self.formGrid.addWidget(self.forgotLabel, 6, 1, 1, 1)

        self.passwordLineEdit = QLineEdit(self.card)
        self.passwordLineEdit.setObjectName(u"passwordLineEdit")
        sizePolicy2.setHeightForWidth(self.passwordLineEdit.sizePolicy().hasHeightForWidth())
        self.passwordLineEdit.setSizePolicy(sizePolicy2)
        self.passwordLineEdit.setEchoMode(QLineEdit.Password)
        self.passwordLineEdit.setClearButtonEnabled(True)

        self.formGrid.addWidget(self.passwordLineEdit, 4, 0, 1, 2)


        self.cardLayout.addLayout(self.formGrid)

        self.cardBottomSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.cardLayout.addItem(self.cardBottomSpacer)

        self.cardLayout.setStretch(0, 1)
        self.cardLayout.setStretch(2, 1)
        self.cardLayout.setStretch(3, 3)
        self.cardLayout.setStretch(4, 1)

        self.centerLayout.addWidget(self.card)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.centerLayout.addItem(self.horizontalSpacer)

        self.centerLayout.setStretch(0, 1)
        self.centerLayout.setStretch(1, 3)
        self.centerLayout.setStretch(2, 2)
        self.centerLayout.setStretch(3, 1)

        self.outerLayout.addLayout(self.centerLayout)

        self.bottomSpacer = QSpacerItem(20, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)

        self.outerLayout.addItem(self.bottomSpacer)


        self.retranslateUi(LoginWindow)

        QMetaObject.connectSlotsByName(LoginWindow)
    # setupUi

    def retranslateUi(self, LoginWindow):
        LoginWindow.setWindowTitle(QCoreApplication.translate("LoginWindow", u"Login", None))
        self.label.setText(QCoreApplication.translate("LoginWindow", u"Welcome Back,\n"
"Explorer", None))
        self.introLabel.setText(QCoreApplication.translate("LoginWindow", u"Discover, compare, and understand every sensor in one place.Dive into interactive playgrounds, visualize real-time data,and unlock the world of electronics\u2014one sensor at a time.", None))
        self.logoLabel.setText(QCoreApplication.translate("LoginWindow", u"Sensor Explorer", None))
        self.other_opt_2.setText(QCoreApplication.translate("LoginWindow", u")", None))
        self.other_opt_3.setText(QCoreApplication.translate("LoginWindow", u"k", None))
        self.other_opt.setText(QCoreApplication.translate("LoginWindow", u"q", None))
        self.usernameLineEdit.setPlaceholderText(QCoreApplication.translate("LoginWindow", u"Email or username", None))
        self.headLabel.setText(QCoreApplication.translate("LoginWindow", u"Please sign in to your account", None))
        self.loginButton.setText(QCoreApplication.translate("LoginWindow", u"Sign in", None))
        self.registerButton.setText(QCoreApplication.translate("LoginWindow", u"Create account", None))
        self.rememberCheckBox.setText(QCoreApplication.translate("LoginWindow", u"Remember me", None))
        self.forgotLabel.setText(QCoreApplication.translate("LoginWindow", u"<html><head/><body><p><a href=\"#\"><span style=\" text-decoration: underline; color:#00ff88;\">Forgot password?</span></a></p></body></html>", None))
        self.passwordLineEdit.setPlaceholderText(QCoreApplication.translate("LoginWindow", u"Password", None))
    # retranslateUi

