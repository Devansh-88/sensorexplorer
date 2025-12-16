from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)
import resource

class Ui_RegisterWindow(object):
    def setupUi(self, RegisterWindow):
        if not RegisterWindow.objectName():
            RegisterWindow.setObjectName(u"RegisterWindow")
        RegisterWindow.resize(960, 540)
        RegisterWindow.setStyleSheet(u"QWidget#RegisterWindow {  \n"
"	border-image: url(:/images/bg_image.png);\n"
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
"QPushButton#registerButton { padding: 8px; borde"
                        "r-radius: 8px; background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #346cff, stop:1 #00c2ff); color: white; font-weight: 700; min-height:40px; }\n"
"QPushButton#registerButton { padding: 6px; border-radius: 8px; background: transparent; border: 1px solid #e2e8f0; min-height:38px; }\n"
"QCheckBox { margin-top: 6px; }\n"
"QLabel#forgotLabel { color: #00ff88; text-decoration: underline; }\n"
"")
        self.outerLayout = QVBoxLayout(RegisterWindow)
        self.outerLayout.setSpacing(0)
        self.outerLayout.setObjectName(u"outerLayout")
        self.topSpacer = QSpacerItem(20, 50, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)

        self.outerLayout.addItem(self.topSpacer)

        self.centerLayout = QHBoxLayout()
        self.centerLayout.setSpacing(0)
        self.centerLayout.setObjectName(u"centerLayout")
        self.leftStretch = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.centerLayout.addItem(self.leftStretch)

        self.InfoText = QWidget(RegisterWindow)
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

        self.label_2 = QLabel(self.InfoText)
        self.label_2.setObjectName(u"label_2")
        font1 = QFont()
        font1.setPointSize(15)
        font1.setBold(False)
        self.label_2.setFont(font1)
        self.label_2.setStyleSheet(u"background:none;\n"
"border:none;\n"
"color:#d6d6d6;\n"
" font-size: 15pt; \n"
"font-weight: 300; \n"
"margin-top:8px;")
        self.label_2.setTextFormat(Qt.PlainText)
        self.label_2.setScaledContents(False)
        self.label_2.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)
        self.label_2.setWordWrap(True)

        self.verticalLayout.addWidget(self.label_2)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_6)

        self.verticalLayout.setStretch(0, 1)
        self.verticalLayout.setStretch(3, 1)

        self.centerLayout.addWidget(self.InfoText)

        self.card = QWidget(RegisterWindow)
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
        self.confirmpasswordLineEdit = QLineEdit(self.card)
        self.confirmpasswordLineEdit.setObjectName(u"confirmpasswordLineEdit")
        self.confirmpasswordLineEdit.setEchoMode(QLineEdit.Password)
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.confirmpasswordLineEdit.sizePolicy().hasHeightForWidth())
        self.confirmpasswordLineEdit.setSizePolicy(sizePolicy1)
        self.confirmpasswordLineEdit.setClearButtonEnabled(True)

        self.formGrid.addWidget(self.confirmpasswordLineEdit, 7, 0, 1, 2)

        self.verticalSpacer_9 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_9, 8, 0, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_3)

        self.other_opt_2 = QPushButton(self.card)
        self.other_opt_2.setObjectName(u"other_opt_2")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.other_opt_2.sizePolicy().hasHeightForWidth())
        self.other_opt_2.setSizePolicy(sizePolicy2)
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
        sizePolicy2.setHeightForWidth(self.other_opt_3.sizePolicy().hasHeightForWidth())
        self.other_opt_3.setSizePolicy(sizePolicy2)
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
        sizePolicy2.setHeightForWidth(self.other_opt.sizePolicy().hasHeightForWidth())
        self.other_opt.setSizePolicy(sizePolicy2)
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

        self.formGrid.addLayout(self.horizontalLayout_2, 14, 0, 1, 2)

        self.usernameLineEdit = QLineEdit(self.card)
        self.usernameLineEdit.setObjectName(u"usernameLineEdit")
        sizePolicy1.setHeightForWidth(self.usernameLineEdit.sizePolicy().hasHeightForWidth())
        self.usernameLineEdit.setSizePolicy(sizePolicy1)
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

        self.formGrid.addItem(self.verticalSpacer_4, 11, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer, 6, 0, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_2, 1, 0, 1, 1)

        self.buttonsLayout = QHBoxLayout()
        self.buttonsLayout.setObjectName(u"buttonsLayout")
        self.registerButton = QPushButton(self.card)
        self.registerButton.setObjectName(u"registerButton")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(1)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.registerButton.sizePolicy().hasHeightForWidth())
        self.registerButton.setSizePolicy(sizePolicy3)
        self.registerButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.registerButton.setStyleSheet(u"background-color: #00e676;\n"
"color:balck;")

        self.buttonsLayout.addWidget(self.registerButton)


        self.formGrid.addLayout(self.buttonsLayout, 12, 0, 1, 2)

        self.verticalSpacer_5 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_5, 13, 0, 1, 1)

        self.passwordLineEdit = QLineEdit(self.card)
        self.passwordLineEdit.setObjectName(u"passwordLineEdit")
        sizePolicy1.setHeightForWidth(self.passwordLineEdit.sizePolicy().hasHeightForWidth())
        self.passwordLineEdit.setSizePolicy(sizePolicy1)
        self.passwordLineEdit.setEchoMode(QLineEdit.Password)
        self.passwordLineEdit.setClearButtonEnabled(True)

        self.formGrid.addWidget(self.passwordLineEdit, 9, 0, 1, 2)

        self.verticalSpacer_10 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_10, 5, 0, 1, 1)

        self.emailLineEdit = QLineEdit(self.card)
        self.emailLineEdit.setObjectName(u"emailLineEdit")
        sizePolicy1.setHeightForWidth(self.emailLineEdit.sizePolicy().hasHeightForWidth())
        self.emailLineEdit.setSizePolicy(sizePolicy1)
        self.emailLineEdit.setClearButtonEnabled(True)

        self.formGrid.addWidget(self.emailLineEdit, 4, 0, 1, 2)

        self.verticalSpacer_11 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_11, 3, 0, 1, 1)

        self.verticalSpacer_12 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.formGrid.addItem(self.verticalSpacer_12, 10, 0, 1, 1)


        self.cardLayout.addLayout(self.formGrid)

        self.cardBottomSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.cardLayout.addItem(self.cardBottomSpacer)

        self.cardLayout.setStretch(0, 1)
        self.cardLayout.setStretch(2, 1)
        self.cardLayout.setStretch(3, 7)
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


        self.retranslateUi(RegisterWindow)

        QMetaObject.connectSlotsByName(RegisterWindow)
    # setupUi

    def retranslateUi(self, RegisterWindow):
        RegisterWindow.setWindowTitle(QCoreApplication.translate("RegisterWindow", u"Login", None))
        self.label.setText(QCoreApplication.translate("RegisterWindow", u"Get Started with\n"
"Sensors", None))
        self.label_2.setText(QCoreApplication.translate("RegisterWindow", u"Create an account to explore sensor behavior,\n"
"visualize data, and learn by experimenting.", None))
        self.logoLabel.setText(QCoreApplication.translate("RegisterWindow", u"Sensor Explorer", None))
        self.confirmpasswordLineEdit.setPlaceholderText(QCoreApplication.translate("RegisterWindow", u"Password", None))
        self.other_opt_2.setText(QCoreApplication.translate("RegisterWindow", u")", None))
        self.other_opt_3.setText(QCoreApplication.translate("RegisterWindow", u"k", None))
        self.other_opt.setText(QCoreApplication.translate("RegisterWindow", u"q", None))
        self.usernameLineEdit.setPlaceholderText(QCoreApplication.translate("RegisterWindow", u"Username", None))
        self.headLabel.setText(QCoreApplication.translate("RegisterWindow", u"Create Your Account", None))
        self.registerButton.setText(QCoreApplication.translate("RegisterWindow", u"Sign up", None))
        self.passwordLineEdit.setPlaceholderText(QCoreApplication.translate("RegisterWindow", u"Confirm Password", None))
        self.emailLineEdit.setPlaceholderText(QCoreApplication.translate("RegisterWindow", u"Email", None))
    # retranslateUi

