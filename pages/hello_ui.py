# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'hello.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QLayout, QLineEdit, QMainWindow,
    QPushButton, QScrollArea, QSizePolicy, QSpacerItem,
    QStackedWidget, QVBoxLayout, QWidget)
import m1_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1600, 1175)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"#leftmenu{\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:0, y2:1,\n"
"        stop:0 #121a18,\n"
"        stop:0.5 #0b1412,\n"
"        stop:1 #060b0a\n"
"    );\n"
"    border-right: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 0px;\n"
"}\n"
"\n"
"\n"
"#mainbody{\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:0, y2:1,\n"
"        stop:0 #121a18,\n"
"        stop:0.5 #0b1412,\n"
"        stop:1 #060b0a\n"
"    );\n"
"    border-left: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 0px;\n"
"}\n"
"#smallmenu{\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:0, y2:1,\n"
"        stop:0 #121a18,\n"
"        stop:0.5 #0b1412,\n"
"        stop:1 #060b0a\n"
"    );\n"
"    border-right: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 0px;\n"
"}\n"
"\n"
"#searchframe {\n"
"    background-color: rgba(10, 20, 25, 250);\n"
"    border: 1.5px solid rgba(0, 255, 136, 200);\n"
"    border-radius: 22px;\n"
"   "
                        " padding-left: 12px;\n"
"    padding-right: 12px;\n"
"    padding-top: 12px;\n"
"    padding-bottom: 12px;\n"
"    font-size: 15px;\n"
"    color: white;\n"
"}\n"
"\n"
"QLineEdit{\n"
"background:transparent;\n"
"border:transparent;\n"
"font-size:12px;\n"
"color:#ffffff;\n"
"}\n"
"\n"
"\n"
"\n"
"")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.smallmenu = QWidget(self.centralwidget)
        self.smallmenu.setObjectName(u"smallmenu")
        self.smallmenu.setMinimumSize(QSize(80, 0))
        self.smallmenu.setMaximumSize(QSize(4000, 16777215))
        self.smallmenu.setStyleSheet(u"QPushButton {\n"
"    background-color:transparent;\n"
"    color:#ffffff;\n"
"    font-size:10px\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"\n"
"}")
        self.verticalLayout_8 = QVBoxLayout(self.smallmenu)
        self.verticalLayout_8.setSpacing(60)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 100, 0, 0)
        self.pushButton_16 = QPushButton(self.smallmenu)
        self.pushButton_16.setObjectName(u"pushButton_16")
        icon = QIcon()
        icon.addFile(u":/icons/activity.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_16.setIcon(icon)
        self.pushButton_16.setIconSize(QSize(40, 40))

        self.verticalLayout_8.addWidget(self.pushButton_16, 0, Qt.AlignHCenter)

        self.pushButton_17 = QPushButton(self.smallmenu)
        self.pushButton_17.setObjectName(u"pushButton_17")
        icon1 = QIcon()
        icon1.addFile(u":/icons/copy.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_17.setIcon(icon1)
        self.pushButton_17.setIconSize(QSize(40, 40))

        self.verticalLayout_8.addWidget(self.pushButton_17, 0, Qt.AlignHCenter)

        self.pushButton_25 = QPushButton(self.smallmenu)
        self.pushButton_25.setObjectName(u"pushButton_25")
        icon2 = QIcon()
        icon2.addFile(u":/icons/globe.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_25.setIcon(icon2)
        self.pushButton_25.setIconSize(QSize(40, 40))

        self.verticalLayout_8.addWidget(self.pushButton_25, 0, Qt.AlignHCenter)

        self.pushButton_26 = QPushButton(self.smallmenu)
        self.pushButton_26.setObjectName(u"pushButton_26")
        icon3 = QIcon()
        icon3.addFile(u":/icons/settings.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_26.setIcon(icon3)
        self.pushButton_26.setIconSize(QSize(40, 40))

        self.verticalLayout_8.addWidget(self.pushButton_26, 0, Qt.AlignHCenter)

        self.pushButton_27 = QPushButton(self.smallmenu)
        self.pushButton_27.setObjectName(u"pushButton_27")
        icon4 = QIcon()
        icon4.addFile(u":/icons/info.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_27.setIcon(icon4)
        self.pushButton_27.setIconSize(QSize(40, 40))

        self.verticalLayout_8.addWidget(self.pushButton_27, 0, Qt.AlignHCenter)

        self.pushButton_28 = QPushButton(self.smallmenu)
        self.pushButton_28.setObjectName(u"pushButton_28")
        icon5 = QIcon()
        icon5.addFile(u":/icons/phone-call.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_28.setIcon(icon5)
        self.pushButton_28.setIconSize(QSize(40, 40))

        self.verticalLayout_8.addWidget(self.pushButton_28, 0, Qt.AlignHCenter)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer)


        self.horizontalLayout.addWidget(self.smallmenu)

        self.leftmenu = QWidget(self.centralwidget)
        self.leftmenu.setObjectName(u"leftmenu")
        self.leftmenu.setMinimumSize(QSize(400, 0))
        self.leftmenu.setMaximumSize(QSize(240, 16777215))
        self.leftmenu.setStyleSheet(u"QPushButton {\n"
"    background-color:transparent;\n"
"    color:#ffffff;\n"
"    font-size:24px\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}\n"
"")
        self.verticalLayout_2 = QVBoxLayout(self.leftmenu)
        self.verticalLayout_2.setSpacing(40)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 20, 0, 300)
        self.label_4 = QLabel(self.leftmenu)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"QLabel {\n"
" \n"
"    color: #c4ffe4;\n"
"    font-size: 40px;\n"
"    padding: 8px 4px;\n"
"    font-family: \"Inter\";\n"
"\n"
"    font-weight: 600;\n"
"    letter-spacing: 2px;\n"
"    background: transparent;\n"
"}\n"
"\n"
"\n"
"")

        self.verticalLayout_2.addWidget(self.label_4, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.pushButton_29 = QPushButton(self.leftmenu)
        self.pushButton_29.setObjectName(u"pushButton_29")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pushButton_29.sizePolicy().hasHeightForWidth())
        self.pushButton_29.setSizePolicy(sizePolicy)
        self.pushButton_29.setMinimumSize(QSize(50, 50))
        self.pushButton_29.setIcon(icon)
        self.pushButton_29.setIconSize(QSize(40, 40))

        self.verticalLayout_2.addWidget(self.pushButton_29, 0, Qt.AlignHCenter)

        self.pushButton_41 = QPushButton(self.leftmenu)
        self.pushButton_41.setObjectName(u"pushButton_41")
        icon6 = QIcon()
        icon6.addFile(u":/icons/map.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_41.setIcon(icon6)
        self.pushButton_41.setIconSize(QSize(40, 40))

        self.verticalLayout_2.addWidget(self.pushButton_41, 0, Qt.AlignHCenter)

        self.pushButton_31 = QPushButton(self.leftmenu)
        self.pushButton_31.setObjectName(u"pushButton_31")
        self.pushButton_31.setIcon(icon2)
        self.pushButton_31.setIconSize(QSize(40, 40))

        self.verticalLayout_2.addWidget(self.pushButton_31, 0, Qt.AlignHCenter)

        self.pushButton_32 = QPushButton(self.leftmenu)
        self.pushButton_32.setObjectName(u"pushButton_32")
        self.pushButton_32.setIcon(icon3)
        self.pushButton_32.setIconSize(QSize(40, 40))

        self.verticalLayout_2.addWidget(self.pushButton_32, 0, Qt.AlignHCenter)

        self.pushButton_35 = QPushButton(self.leftmenu)
        self.pushButton_35.setObjectName(u"pushButton_35")
        self.pushButton_35.setIcon(icon4)
        self.pushButton_35.setIconSize(QSize(40, 40))

        self.verticalLayout_2.addWidget(self.pushButton_35, 0, Qt.AlignHCenter)

        self.pushButton_36 = QPushButton(self.leftmenu)
        self.pushButton_36.setObjectName(u"pushButton_36")
        self.pushButton_36.setIcon(icon5)
        self.pushButton_36.setIconSize(QSize(40, 40))

        self.verticalLayout_2.addWidget(self.pushButton_36, 0, Qt.AlignHCenter)


        self.horizontalLayout.addWidget(self.leftmenu)

        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setStyleSheet(u"")
        self.sensorlibrary = QWidget()
        self.sensorlibrary.setObjectName(u"sensorlibrary")
        self.sensorlibrary.setStyleSheet(u"")
        self.horizontalLayout_5 = QHBoxLayout(self.sensorlibrary)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.mainbody = QWidget(self.sensorlibrary)
        self.mainbody.setObjectName(u"mainbody")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.mainbody.sizePolicy().hasHeightForWidth())
        self.mainbody.setSizePolicy(sizePolicy1)
        self.mainbody.setStyleSheet(u"")
        self.verticalLayout = QVBoxLayout(self.mainbody)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.widget_3 = QWidget(self.mainbody)
        self.widget_3.setObjectName(u"widget_3")
        self.verticalLayout_5 = QVBoxLayout(self.widget_3)
        self.verticalLayout_5.setSpacing(30)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(10, 10, 10, 10)
        self.widget_4 = QWidget(self.widget_3)
        self.widget_4.setObjectName(u"widget_4")
        self.horizontalLayout_2 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pushButton = QPushButton(self.widget_4)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setStyleSheet(u"QPushButton {\n"
"    background-color: transparent;\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        icon7 = QIcon()
        icon7.addFile(u":/icons/menu.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon7)
        self.pushButton.setIconSize(QSize(40, 40))
        self.pushButton.setCheckable(True)

        self.horizontalLayout_2.addWidget(self.pushButton, 0, Qt.AlignLeft)

        self.label = QLabel(self.widget_4)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"QLabel {\n"
"   font-family: \"Inter\";\n"
"    font-size: 40px;\n"
"    font-weight: 600;\n"
"    letter-spacing: 2px;\n"
"    color: #c4ffe4;\n"
"    background: transparent;\n"
"}\n"
"")

        self.horizontalLayout_2.addWidget(self.label, 0, Qt.AlignHCenter)

        self.pushButton_2 = QPushButton(self.widget_4)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setStyleSheet(u"QPushButton {\n"
"    background:transparent;\n"
"border:2px solid #00ff88;\n"
"border-radius:10px\n"
"\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        icon8 = QIcon()
        icon8.addFile(u":/icons/user.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_2.setIcon(icon8)
        self.pushButton_2.setIconSize(QSize(40, 40))

        self.horizontalLayout_2.addWidget(self.pushButton_2, 0, Qt.AlignRight)


        self.verticalLayout_5.addWidget(self.widget_4)

        self.searchframe = QFrame(self.widget_3)
        self.searchframe.setObjectName(u"searchframe")
        sizePolicy1.setHeightForWidth(self.searchframe.sizePolicy().hasHeightForWidth())
        self.searchframe.setSizePolicy(sizePolicy1)
        self.searchframe.setMinimumSize(QSize(1000, 30))
        self.searchframe.setMaximumSize(QSize(160, 160))
        self.searchframe.setStyleSheet(u"QLineEdit#searchBar::placeholder {\n"
"    color: rgba(180, 220, 200, 120);\n"
"}\n"
"\n"
"")
        self.searchframe.setFrameShape(QFrame.NoFrame)
        self.searchframe.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.searchframe)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.searchframe)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(25, 25))
        self.label_2.setMaximumSize(QSize(25, 25))
        self.label_2.setPixmap(QPixmap(u":/icons/search.svg"))
        self.label_2.setScaledContents(True)

        self.horizontalLayout_6.addWidget(self.label_2)

        self.lineEdit = QLineEdit(self.searchframe)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setStyleSheet(u"QLineEdit::placeholder {\n"
"    color: rgba(150, 150, 150, 180);\n"
"}\n"
"")

        self.horizontalLayout_6.addWidget(self.lineEdit)


        self.verticalLayout_5.addWidget(self.searchframe, 0, Qt.AlignHCenter|Qt.AlignBottom)


        self.verticalLayout.addWidget(self.widget_3)

        self.widget = QWidget(self.mainbody)
        self.widget.setObjectName(u"widget")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.widget.sizePolicy().hasHeightForWidth())
        self.widget.setSizePolicy(sizePolicy2)
        self.verticalLayout_3 = QVBoxLayout(self.widget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.widget_7 = QWidget(self.widget)
        self.widget_7.setObjectName(u"widget_7")
        self.widget_7.setMinimumSize(QSize(30, 30))
        self.widget_7.setStyleSheet(u"QPushButton {\n"
"    background-color:transparent;\n"
"    color:#c4ffe4;\n"
"    font-size:20px;\n"
" ;\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"\n"
"}")
        self.horizontalLayout_7 = QHBoxLayout(self.widget_7)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.pushButton_9 = QPushButton(self.widget_7)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setMinimumSize(QSize(0, 0))

        self.horizontalLayout_7.addWidget(self.pushButton_9, 0, Qt.AlignHCenter)

        self.pushButton_10 = QPushButton(self.widget_7)
        self.pushButton_10.setObjectName(u"pushButton_10")

        self.horizontalLayout_7.addWidget(self.pushButton_10, 0, Qt.AlignHCenter)

        self.pushButton_11 = QPushButton(self.widget_7)
        self.pushButton_11.setObjectName(u"pushButton_11")

        self.horizontalLayout_7.addWidget(self.pushButton_11, 0, Qt.AlignHCenter)

        self.pushButton_12 = QPushButton(self.widget_7)
        self.pushButton_12.setObjectName(u"pushButton_12")

        self.horizontalLayout_7.addWidget(self.pushButton_12, 0, Qt.AlignHCenter)

        self.pushButton_13 = QPushButton(self.widget_7)
        self.pushButton_13.setObjectName(u"pushButton_13")

        self.horizontalLayout_7.addWidget(self.pushButton_13, 0, Qt.AlignHCenter)

        self.pushButton_14 = QPushButton(self.widget_7)
        self.pushButton_14.setObjectName(u"pushButton_14")

        self.horizontalLayout_7.addWidget(self.pushButton_14, 0, Qt.AlignHCenter)


        self.verticalLayout_3.addWidget(self.widget_7)

        self.scrollArea = QScrollArea(self.widget)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setStyleSheet(u"QScrollArea{\n"
"background:transparent;\n"
"border:transparent;\n"
"}\n"
"QScrollBar:vertical{\n"
"     width:0px\n"
"}\n"
"QScrollBar:horizontal{\n"
"    height:0px\n"
"}")
        self.scrollArea.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scrollArea.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scrollArea.setWidgetResizable(True)
        self.content = QWidget()
        self.content.setObjectName(u"content")
        self.content.setGeometry(QRect(0, 0, 1098, 1000))
        self.content.setStyleSheet(u"#content {\n"
"    background:#0B0f0d;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"\n"
"\n"
"QPushButton {\n"
"    background-color: rgba(0, 255, 136, 30);\n"
"font-family:'Inter';\n"
"    color: #ffffff;\n"
"    border: 1px solid #00ff88;\n"
"    border-radius: 10px;\n"
"    padding: 6px 14px;\n"
"    font-size:20px\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: rgba(0, 255, 136, 60);\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: rgba(0, 255, 136, 90);\n"
"}\n"
"QLabel {\n"
"    color: #eafff7;\n"
"    font-size: 30px;\n"
"    font-weight: 600;\n"
"    background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"\n"
"")
        self.gridLayout = QGridLayout(self.content)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.sensorcard_10 = QWidget(self.content)
        self.sensorcard_10.setObjectName(u"sensorcard_10")
        self.sensorcard_10.setMinimumSize(QSize(200, 200))
        self.sensorcard_10.setStyleSheet(u"#sensorcard_10{\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_12 = QHBoxLayout(self.sensorcard_10)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.verticalLayout_11 = QVBoxLayout()
        self.verticalLayout_11.setSpacing(20)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(-1, 25, -1, 25)
        self.label_13 = QLabel(self.sensorcard_10)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setStyleSheet(u"")

        self.verticalLayout_11.addWidget(self.label_13, 0, Qt.AlignHCenter)

        self.pushButton_19 = QPushButton(self.sensorcard_10)
        self.pushButton_19.setObjectName(u"pushButton_19")

        self.verticalLayout_11.addWidget(self.pushButton_19, 0, Qt.AlignHCenter)


        self.horizontalLayout_12.addLayout(self.verticalLayout_11)

        self.label_14 = QLabel(self.sensorcard_10)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setEnabled(True)
        self.label_14.setMaximumSize(QSize(180, 180))
        self.label_14.setPixmap(QPixmap(u":/icons/ldr.png"))
        self.label_14.setScaledContents(True)
        self.label_14.setAlignment(Qt.AlignCenter)
        self.label_14.setIndent(0)

        self.horizontalLayout_12.addWidget(self.label_14)

        self.horizontalLayout_12.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_10, 1, 0, 1, 1)

        self.sensorcard_13 = QWidget(self.content)
        self.sensorcard_13.setObjectName(u"sensorcard_13")
        self.sensorcard_13.setMinimumSize(QSize(320, 200))
        self.sensorcard_13.setStyleSheet(u"#sensorcard_13 {\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_15 = QHBoxLayout(self.sensorcard_13)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.verticalLayout_14 = QVBoxLayout()
        self.verticalLayout_14.setSpacing(20)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(-1, 25, -1, 25)
        self.label_19 = QLabel(self.sensorcard_13)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"")

        self.verticalLayout_14.addWidget(self.label_19, 0, Qt.AlignHCenter)

        self.pushButton_22 = QPushButton(self.sensorcard_13)
        self.pushButton_22.setObjectName(u"pushButton_22")

        self.verticalLayout_14.addWidget(self.pushButton_22, 0, Qt.AlignHCenter)


        self.horizontalLayout_15.addLayout(self.verticalLayout_14)

        self.label_20 = QLabel(self.sensorcard_13)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setEnabled(True)
        self.label_20.setMaximumSize(QSize(180, 180))
        self.label_20.setPixmap(QPixmap(u":/icons/ir.png"))
        self.label_20.setScaledContents(True)
        self.label_20.setAlignment(Qt.AlignCenter)
        self.label_20.setIndent(0)

        self.horizontalLayout_15.addWidget(self.label_20)

        self.horizontalLayout_15.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_13, 2, 1, 1, 1)

        self.sensorcard_14 = QWidget(self.content)
        self.sensorcard_14.setObjectName(u"sensorcard_14")
        self.sensorcard_14.setMinimumSize(QSize(320, 200))
        self.sensorcard_14.setStyleSheet(u"#sensorcard_14 {\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_16 = QHBoxLayout(self.sensorcard_14)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.verticalLayout_15 = QVBoxLayout()
        self.verticalLayout_15.setSpacing(20)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(-1, 25, -1, 25)
        self.label_21 = QLabel(self.sensorcard_14)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setStyleSheet(u"")

        self.verticalLayout_15.addWidget(self.label_21, 0, Qt.AlignHCenter)

        self.pushButton_23 = QPushButton(self.sensorcard_14)
        self.pushButton_23.setObjectName(u"pushButton_23")

        self.verticalLayout_15.addWidget(self.pushButton_23, 0, Qt.AlignHCenter)


        self.horizontalLayout_16.addLayout(self.verticalLayout_15)

        self.label_22 = QLabel(self.sensorcard_14)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setEnabled(True)
        self.label_22.setMaximumSize(QSize(180, 180))
        self.label_22.setPixmap(QPixmap(u":/icons/acceleratometer.png"))
        self.label_22.setScaledContents(True)
        self.label_22.setAlignment(Qt.AlignCenter)
        self.label_22.setIndent(0)

        self.horizontalLayout_16.addWidget(self.label_22)

        self.horizontalLayout_16.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_14, 3, 0, 1, 1)

        self.sensorcard_15 = QWidget(self.content)
        self.sensorcard_15.setObjectName(u"sensorcard_15")
        self.sensorcard_15.setMinimumSize(QSize(320, 200))
        self.sensorcard_15.setStyleSheet(u"#sensorcard_15 {\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_17 = QHBoxLayout(self.sensorcard_15)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.verticalLayout_16 = QVBoxLayout()
        self.verticalLayout_16.setSpacing(20)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(-1, 25, -1, 25)
        self.label_23 = QLabel(self.sensorcard_15)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setStyleSheet(u"")

        self.verticalLayout_16.addWidget(self.label_23, 0, Qt.AlignHCenter)

        self.pushButton_24 = QPushButton(self.sensorcard_15)
        self.pushButton_24.setObjectName(u"pushButton_24")

        self.verticalLayout_16.addWidget(self.pushButton_24, 0, Qt.AlignHCenter)


        self.horizontalLayout_17.addLayout(self.verticalLayout_16)

        self.label_24 = QLabel(self.sensorcard_15)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setEnabled(True)
        self.label_24.setMaximumSize(QSize(180, 180))
        self.label_24.setPixmap(QPixmap(u":/icons/gyrosope.png"))
        self.label_24.setScaledContents(True)
        self.label_24.setAlignment(Qt.AlignCenter)
        self.label_24.setIndent(0)

        self.horizontalLayout_17.addWidget(self.label_24)

        self.horizontalLayout_17.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_15, 3, 1, 1, 1)

        self.sensorcard_11 = QWidget(self.content)
        self.sensorcard_11.setObjectName(u"sensorcard_11")
        self.sensorcard_11.setMinimumSize(QSize(320, 200))
        self.sensorcard_11.setStyleSheet(u"#sensorcard_11{\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_13 = QHBoxLayout(self.sensorcard_11)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.verticalLayout_12 = QVBoxLayout()
        self.verticalLayout_12.setSpacing(20)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(-1, 25, -1, 25)
        self.label_15 = QLabel(self.sensorcard_11)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setStyleSheet(u"")

        self.verticalLayout_12.addWidget(self.label_15, 0, Qt.AlignHCenter)

        self.pushButton_20 = QPushButton(self.sensorcard_11)
        self.pushButton_20.setObjectName(u"pushButton_20")

        self.verticalLayout_12.addWidget(self.pushButton_20, 0, Qt.AlignHCenter)


        self.horizontalLayout_13.addLayout(self.verticalLayout_12)

        self.label_16 = QLabel(self.sensorcard_11)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setEnabled(True)
        self.label_16.setMaximumSize(QSize(180, 180))
        self.label_16.setPixmap(QPixmap(u":/icons/Gas sensor.png"))
        self.label_16.setScaledContents(True)
        self.label_16.setAlignment(Qt.AlignCenter)
        self.label_16.setIndent(0)

        self.horizontalLayout_13.addWidget(self.label_16)

        self.horizontalLayout_13.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_11, 1, 1, 1, 1)

        self.sensorcard_9 = QWidget(self.content)
        self.sensorcard_9.setObjectName(u"sensorcard_9")
        self.sensorcard_9.setMinimumSize(QSize(320, 200))
        self.sensorcard_9.setStyleSheet(u"#sensorcard_9 {\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_11 = QHBoxLayout(self.sensorcard_9)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setSizeConstraint(QLayout.SetMinimumSize)
        self.verticalLayout_10 = QVBoxLayout()
        self.verticalLayout_10.setSpacing(20)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(-1, 25, -1, 25)
        self.label_11 = QLabel(self.sensorcard_9)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setStyleSheet(u"")

        self.verticalLayout_10.addWidget(self.label_11, 0, Qt.AlignHCenter)

        self.pushButton_18 = QPushButton(self.sensorcard_9)
        self.pushButton_18.setObjectName(u"pushButton_18")

        self.verticalLayout_10.addWidget(self.pushButton_18, 0, Qt.AlignHCenter)


        self.horizontalLayout_11.addLayout(self.verticalLayout_10)

        self.label_12 = QLabel(self.sensorcard_9)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setEnabled(True)
        self.label_12.setMaximumSize(QSize(180, 180))
        self.label_12.setPixmap(QPixmap(u":/icons/temprature.png"))
        self.label_12.setScaledContents(True)
        self.label_12.setAlignment(Qt.AlignCenter)
        self.label_12.setIndent(0)

        self.horizontalLayout_11.addWidget(self.label_12)

        self.horizontalLayout_11.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_9, 0, 1, 1, 1)

        self.sensorcard_12 = QWidget(self.content)
        self.sensorcard_12.setObjectName(u"sensorcard_12")
        self.sensorcard_12.setMinimumSize(QSize(320, 200))
        self.sensorcard_12.setStyleSheet(u"#sensorcard_12{\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_14 = QHBoxLayout(self.sensorcard_12)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.verticalLayout_13 = QVBoxLayout()
        self.verticalLayout_13.setSpacing(20)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(-1, 25, -1, 25)
        self.label_17 = QLabel(self.sensorcard_12)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setStyleSheet(u"")

        self.verticalLayout_13.addWidget(self.label_17, 0, Qt.AlignHCenter)

        self.pushButton_21 = QPushButton(self.sensorcard_12)
        self.pushButton_21.setObjectName(u"pushButton_21")

        self.verticalLayout_13.addWidget(self.pushButton_21, 0, Qt.AlignHCenter)


        self.horizontalLayout_14.addLayout(self.verticalLayout_13)

        self.label_18 = QLabel(self.sensorcard_12)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setEnabled(True)
        self.label_18.setMaximumSize(QSize(180, 180))
        self.label_18.setPixmap(QPixmap(u":/icons/sound.png"))
        self.label_18.setScaledContents(True)
        self.label_18.setAlignment(Qt.AlignCenter)
        self.label_18.setIndent(0)

        self.horizontalLayout_14.addWidget(self.label_18)

        self.horizontalLayout_14.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_12, 2, 0, 1, 1)

        self.sensorcard_8 = QWidget(self.content)
        self.sensorcard_8.setObjectName(u"sensorcard_8")
        self.sensorcard_8.setMinimumSize(QSize(320, 200))
        self.sensorcard_8.setStyleSheet(u"#sensorcard_8 {\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_8 = QHBoxLayout(self.sensorcard_8)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setSpacing(20)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(-1, 25, -1, 25)
        self.label_8 = QLabel(self.sensorcard_8)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setStyleSheet(u"")

        self.verticalLayout_7.addWidget(self.label_8, 0, Qt.AlignHCenter)

        self.pushButton_15 = QPushButton(self.sensorcard_8)
        self.pushButton_15.setObjectName(u"pushButton_15")

        self.verticalLayout_7.addWidget(self.pushButton_15, 0, Qt.AlignHCenter)


        self.horizontalLayout_8.addLayout(self.verticalLayout_7)

        self.label_5 = QLabel(self.sensorcard_8)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setEnabled(True)
        self.label_5.setMaximumSize(QSize(180, 180))
        self.label_5.setPixmap(QPixmap(u":/icons/ultrasonic.png"))
        self.label_5.setScaledContents(True)
        self.label_5.setAlignment(Qt.AlignCenter)
        self.label_5.setIndent(0)

        self.horizontalLayout_8.addWidget(self.label_5)


        self.gridLayout.addWidget(self.sensorcard_8, 0, 0, 1, 1)

        self.sensorcard_24 = QWidget(self.content)
        self.sensorcard_24.setObjectName(u"sensorcard_24")
        self.sensorcard_24.setMinimumSize(QSize(320, 200))
        self.sensorcard_24.setStyleSheet(u"#sensorcard_24 {\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_26 = QHBoxLayout(self.sensorcard_24)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.verticalLayout_25 = QVBoxLayout()
        self.verticalLayout_25.setSpacing(20)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.verticalLayout_25.setContentsMargins(-1, 25, -1, 25)
        self.label_41 = QLabel(self.sensorcard_24)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setStyleSheet(u"")

        self.verticalLayout_25.addWidget(self.label_41, 0, Qt.AlignHCenter)

        self.pushButton_33 = QPushButton(self.sensorcard_24)
        self.pushButton_33.setObjectName(u"pushButton_33")

        self.verticalLayout_25.addWidget(self.pushButton_33, 0, Qt.AlignHCenter)


        self.horizontalLayout_26.addLayout(self.verticalLayout_25)

        self.label_42 = QLabel(self.sensorcard_24)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setEnabled(True)
        self.label_42.setMaximumSize(QSize(180, 180))
        self.label_42.setPixmap(QPixmap(u":/icons/potentio.png"))
        self.label_42.setScaledContents(True)
        self.label_42.setAlignment(Qt.AlignCenter)
        self.label_42.setIndent(0)

        self.horizontalLayout_26.addWidget(self.label_42)

        self.horizontalLayout_26.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_24, 4, 0, 1, 1)

        self.sensorcard_25 = QWidget(self.content)
        self.sensorcard_25.setObjectName(u"sensorcard_25")
        self.sensorcard_25.setMinimumSize(QSize(320, 200))
        self.sensorcard_25.setStyleSheet(u"#sensorcard_25 {\n"
"    background:#000000;\n"
"    border: 1px solid rgba(0, 255, 136, 60);\n"
"    border-radius: 16px;\n"
"}\n"
"")
        self.horizontalLayout_27 = QHBoxLayout(self.sensorcard_25)
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.verticalLayout_26 = QVBoxLayout()
        self.verticalLayout_26.setSpacing(20)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_26.setContentsMargins(-1, 25, -1, 25)
        self.label_43 = QLabel(self.sensorcard_25)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setStyleSheet(u"")

        self.verticalLayout_26.addWidget(self.label_43, 0, Qt.AlignHCenter)

        self.pushButton_34 = QPushButton(self.sensorcard_25)
        self.pushButton_34.setObjectName(u"pushButton_34")

        self.verticalLayout_26.addWidget(self.pushButton_34, 0, Qt.AlignHCenter)


        self.horizontalLayout_27.addLayout(self.verticalLayout_26)

        self.label_44 = QLabel(self.sensorcard_25)
        self.label_44.setObjectName(u"label_44")
        self.label_44.setEnabled(True)
        self.label_44.setMaximumSize(QSize(180, 180))
        self.label_44.setPixmap(QPixmap(u":/icons/bump.png"))
        self.label_44.setScaledContents(True)
        self.label_44.setAlignment(Qt.AlignCenter)
        self.label_44.setIndent(0)

        self.horizontalLayout_27.addWidget(self.label_44)

        self.horizontalLayout_27.setStretch(1, 1)

        self.gridLayout.addWidget(self.sensorcard_25, 4, 1, 1, 1)

        self.scrollArea.setWidget(self.content)

        self.verticalLayout_3.addWidget(self.scrollArea)


        self.verticalLayout.addWidget(self.widget)


        self.horizontalLayout_5.addWidget(self.mainbody)

        self.stackedWidget.addWidget(self.sensorlibrary)
        self.dashboard = QWidget()
        self.dashboard.setObjectName(u"dashboard")
        self.verticalLayout_17 = QVBoxLayout(self.dashboard)
        self.verticalLayout_17.setSpacing(0)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.widget_8 = QWidget(self.dashboard)
        self.widget_8.setObjectName(u"widget_8")
        self.widget_8.setStyleSheet(u"#widget_8{\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:0, y2:1,\n"
"        stop:0 #121a18,\n"
"        stop:0.5 #0b1412,\n"
"        stop:1 #060b0a\n"
"    );\n"
"    border-right: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 0px;\n"
"}")
        self.horizontalLayout_28 = QHBoxLayout(self.widget_8)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.frame_3 = QFrame(self.widget_8)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_23 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_23.setSpacing(0)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.widget_15 = QWidget(self.frame_3)
        self.widget_15.setObjectName(u"widget_15")
        self.horizontalLayout_24 = QHBoxLayout(self.widget_15)
        self.horizontalLayout_24.setSpacing(0)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.horizontalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.pushButton_6 = QPushButton(self.widget_15)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setStyleSheet(u"QPushButton {\n"
"    background-color: transparent;\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_6.setIcon(icon7)
        self.pushButton_6.setIconSize(QSize(24, 24))
        self.pushButton_6.setCheckable(True)

        self.horizontalLayout_24.addWidget(self.pushButton_6, 0, Qt.AlignLeft|Qt.AlignTop)


        self.horizontalLayout_23.addWidget(self.widget_15, 0, Qt.AlignLeft)

        self.widget_16 = QWidget(self.frame_3)
        self.widget_16.setObjectName(u"widget_16")
        self.horizontalLayout_25 = QHBoxLayout(self.widget_16)
        self.horizontalLayout_25.setSpacing(0)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_25.setContentsMargins(0, 0, -1, 0)
        self.label_6 = QLabel(self.widget_16)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"QLabel {\n"
"   font-family: \"Inter\";\n"
"    font-size: 30px;\n"
"    font-weight: 600;\n"
"    letter-spacing: 2px;\n"
"    color: #c4ffe4;\n"
"    background: transparent;\n"
"}\n"
"")

        self.horizontalLayout_25.addWidget(self.label_6, 0, Qt.AlignHCenter)


        self.horizontalLayout_23.addWidget(self.widget_16, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.widget_17 = QWidget(self.frame_3)
        self.widget_17.setObjectName(u"widget_17")
        self.verticalLayout_19 = QVBoxLayout(self.widget_17)
        self.verticalLayout_19.setSpacing(0)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.verticalLayout_19.setContentsMargins(0, 0, -1, 0)
        self.pushButton_37 = QPushButton(self.widget_17)
        self.pushButton_37.setObjectName(u"pushButton_37")
        self.pushButton_37.setStyleSheet(u"QPushButton {\n"
"    background:transparent;\n"
"border:2px solid #00ff88;\n"
"border-radius:10px\n"
"\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_37.setIcon(icon8)
        self.pushButton_37.setIconSize(QSize(25, 25))

        self.verticalLayout_19.addWidget(self.pushButton_37, 0, Qt.AlignRight|Qt.AlignTop)


        self.horizontalLayout_23.addWidget(self.widget_17, 0, Qt.AlignRight)


        self.horizontalLayout_28.addWidget(self.frame_3)


        self.verticalLayout_17.addWidget(self.widget_8)

        self.stackedWidget.addWidget(self.dashboard)
        self.playground = QWidget()
        self.playground.setObjectName(u"playground")
        self.horizontalLayout_22 = QHBoxLayout(self.playground)
        self.horizontalLayout_22.setSpacing(0)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.horizontalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.widget_13 = QWidget(self.playground)
        self.widget_13.setObjectName(u"widget_13")
        self.widget_13.setStyleSheet(u"#widget_13{\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:0, y2:1,\n"
"        stop:0 #121a18,\n"
"        stop:0.5 #0b1412,\n"
"        stop:1 #060b0a\n"
"    );\n"
"    border-right: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 0px;\n"
"}")
        self.verticalLayout_18 = QVBoxLayout(self.widget_13)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.frame_2 = QFrame(self.widget_13)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_9.setSpacing(0)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.widget_9 = QWidget(self.frame_2)
        self.widget_9.setObjectName(u"widget_9")
        self.horizontalLayout_10 = QHBoxLayout(self.widget_9)
        self.horizontalLayout_10.setSpacing(0)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.pushButton_3 = QPushButton(self.widget_9)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setStyleSheet(u"QPushButton {\n"
"    background-color: transparent;\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_3.setIcon(icon7)
        self.pushButton_3.setIconSize(QSize(24, 24))
        self.pushButton_3.setCheckable(True)

        self.horizontalLayout_10.addWidget(self.pushButton_3, 0, Qt.AlignLeft|Qt.AlignTop)


        self.horizontalLayout_9.addWidget(self.widget_9, 0, Qt.AlignLeft)

        self.widget_10 = QWidget(self.frame_2)
        self.widget_10.setObjectName(u"widget_10")
        self.horizontalLayout_18 = QHBoxLayout(self.widget_10)
        self.horizontalLayout_18.setSpacing(0)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(0, 0, -1, 0)
        self.label_3 = QLabel(self.widget_10)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"QLabel {\n"
"   font-family: \"Inter\";\n"
"    font-size: 30px;\n"
"    font-weight: 600;\n"
"    letter-spacing: 2px;\n"
"    color: #c4ffe4;\n"
"    background: transparent;\n"
"}\n"
"")

        self.horizontalLayout_18.addWidget(self.label_3, 0, Qt.AlignHCenter)


        self.horizontalLayout_9.addWidget(self.widget_10, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.widget_14 = QWidget(self.frame_2)
        self.widget_14.setObjectName(u"widget_14")
        self.verticalLayout_6 = QVBoxLayout(self.widget_14)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, -1, 0)
        self.pushButton_4 = QPushButton(self.widget_14)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setStyleSheet(u"QPushButton {\n"
"    background:transparent;\n"
"border:2px solid #00ff88;\n"
"border-radius:10px\n"
"\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_4.setIcon(icon8)
        self.pushButton_4.setIconSize(QSize(25, 25))

        self.verticalLayout_6.addWidget(self.pushButton_4, 0, Qt.AlignRight|Qt.AlignTop)


        self.horizontalLayout_9.addWidget(self.widget_14, 0, Qt.AlignRight)


        self.verticalLayout_18.addWidget(self.frame_2)


        self.horizontalLayout_22.addWidget(self.widget_13)

        self.stackedWidget.addWidget(self.playground)
        self.settings = QWidget()
        self.settings.setObjectName(u"settings")
        self.horizontalLayout_21 = QHBoxLayout(self.settings)
        self.horizontalLayout_21.setSpacing(0)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.widget_12 = QWidget(self.settings)
        self.widget_12.setObjectName(u"widget_12")
        self.widget_12.setStyleSheet(u"#widget_12{\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:0, y2:1,\n"
"        stop:0 #121a18,\n"
"        stop:0.5 #0b1412,\n"
"        stop:1 #060b0a\n"
"    );\n"
"    border-right: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 0px;\n"
"}")
        self.horizontalLayout_32 = QHBoxLayout(self.widget_12)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.frame_5 = QFrame(self.widget_12)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_29 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_29.setSpacing(0)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.widget_18 = QWidget(self.frame_5)
        self.widget_18.setObjectName(u"widget_18")
        self.horizontalLayout_30 = QHBoxLayout(self.widget_18)
        self.horizontalLayout_30.setSpacing(0)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.pushButton_39 = QPushButton(self.widget_18)
        self.pushButton_39.setObjectName(u"pushButton_39")
        self.pushButton_39.setStyleSheet(u"QPushButton {\n"
"    background-color: transparent;\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_39.setIcon(icon7)
        self.pushButton_39.setIconSize(QSize(24, 24))
        self.pushButton_39.setCheckable(True)

        self.horizontalLayout_30.addWidget(self.pushButton_39, 0, Qt.AlignLeft|Qt.AlignTop)


        self.horizontalLayout_29.addWidget(self.widget_18, 0, Qt.AlignLeft)

        self.widget_19 = QWidget(self.frame_5)
        self.widget_19.setObjectName(u"widget_19")
        self.horizontalLayout_31 = QHBoxLayout(self.widget_19)
        self.horizontalLayout_31.setSpacing(0)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.horizontalLayout_31.setContentsMargins(0, 0, -1, 0)
        self.label_7 = QLabel(self.widget_19)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"QLabel {\n"
"   font-family: \"Inter\";\n"
"    font-size: 30px;\n"
"    font-weight: 600;\n"
"    letter-spacing: 2px;\n"
"    color: #c4ffe4;\n"
"    background: transparent;\n"
"}\n"
"")

        self.horizontalLayout_31.addWidget(self.label_7, 0, Qt.AlignHCenter)


        self.horizontalLayout_29.addWidget(self.widget_19, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.widget_20 = QWidget(self.frame_5)
        self.widget_20.setObjectName(u"widget_20")
        self.verticalLayout_20 = QVBoxLayout(self.widget_20)
        self.verticalLayout_20.setSpacing(0)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.verticalLayout_20.setContentsMargins(0, 0, -1, 0)
        self.pushButton_40 = QPushButton(self.widget_20)
        self.pushButton_40.setObjectName(u"pushButton_40")
        self.pushButton_40.setStyleSheet(u"QPushButton {\n"
"    background:transparent;\n"
"border:2px solid #00ff88;\n"
"border-radius:10px\n"
"\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_40.setIcon(icon8)
        self.pushButton_40.setIconSize(QSize(25, 25))

        self.verticalLayout_20.addWidget(self.pushButton_40, 0, Qt.AlignRight|Qt.AlignTop)


        self.horizontalLayout_29.addWidget(self.widget_20, 0, Qt.AlignRight)


        self.horizontalLayout_32.addWidget(self.frame_5)


        self.horizontalLayout_21.addWidget(self.widget_12)

        self.stackedWidget.addWidget(self.settings)
        self.aboutus = QWidget()
        self.aboutus.setObjectName(u"aboutus")
        self.horizontalLayout_20 = QHBoxLayout(self.aboutus)
        self.horizontalLayout_20.setSpacing(0)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.widget_11 = QWidget(self.aboutus)
        self.widget_11.setObjectName(u"widget_11")
        self.widget_11.setStyleSheet(u"#widget_11{\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:0, y2:1,\n"
"        stop:0 #121a18,\n"
"        stop:0.5 #0b1412,\n"
"        stop:1 #060b0a\n"
"    );\n"
"    border-right: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 0px;\n"
"}")
        self.horizontalLayout_40 = QHBoxLayout(self.widget_11)
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.frame_6 = QFrame(self.widget_11)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_33 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_33.setSpacing(0)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.horizontalLayout_33.setContentsMargins(0, 0, 0, 0)
        self.widget_21 = QWidget(self.frame_6)
        self.widget_21.setObjectName(u"widget_21")
        self.horizontalLayout_34 = QHBoxLayout(self.widget_21)
        self.horizontalLayout_34.setSpacing(0)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.horizontalLayout_34.setContentsMargins(0, 0, 0, 0)
        self.pushButton_5 = QPushButton(self.widget_21)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setStyleSheet(u"QPushButton {\n"
"    background-color: transparent;\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_5.setIcon(icon7)
        self.pushButton_5.setIconSize(QSize(24, 24))
        self.pushButton_5.setCheckable(True)

        self.horizontalLayout_34.addWidget(self.pushButton_5, 0, Qt.AlignLeft|Qt.AlignTop)


        self.horizontalLayout_33.addWidget(self.widget_21, 0, Qt.AlignLeft)

        self.widget_22 = QWidget(self.frame_6)
        self.widget_22.setObjectName(u"widget_22")
        self.horizontalLayout_35 = QHBoxLayout(self.widget_22)
        self.horizontalLayout_35.setSpacing(0)
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.horizontalLayout_35.setContentsMargins(0, 0, -1, 0)
        self.label_9 = QLabel(self.widget_22)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setStyleSheet(u"QLabel {\n"
"   font-family: \"Inter\";\n"
"    font-size: 30px;\n"
"    font-weight: 600;\n"
"    letter-spacing: 2px;\n"
"    color: #c4ffe4;\n"
"    background: transparent;\n"
"}\n"
"")

        self.horizontalLayout_35.addWidget(self.label_9, 0, Qt.AlignHCenter)


        self.horizontalLayout_33.addWidget(self.widget_22, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.widget_23 = QWidget(self.frame_6)
        self.widget_23.setObjectName(u"widget_23")
        self.verticalLayout_21 = QVBoxLayout(self.widget_23)
        self.verticalLayout_21.setSpacing(0)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(0, 0, -1, 0)
        self.pushButton_8 = QPushButton(self.widget_23)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setStyleSheet(u"QPushButton {\n"
"    background:transparent;\n"
"border:2px solid #00ff88;\n"
"border-radius:10px\n"
"\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_8.setIcon(icon8)
        self.pushButton_8.setIconSize(QSize(25, 25))

        self.verticalLayout_21.addWidget(self.pushButton_8, 0, Qt.AlignRight|Qt.AlignTop)


        self.horizontalLayout_33.addWidget(self.widget_23, 0, Qt.AlignRight)


        self.horizontalLayout_40.addWidget(self.frame_6)


        self.horizontalLayout_20.addWidget(self.widget_11)

        self.stackedWidget.addWidget(self.aboutus)
        self.contactus = QWidget()
        self.contactus.setObjectName(u"contactus")
        self.contactus.setStyleSheet(u"")
        self.horizontalLayout_19 = QHBoxLayout(self.contactus)
        self.horizontalLayout_19.setSpacing(0)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.widget_2 = QWidget(self.contactus)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setStyleSheet(u"#widget_2{\n"
"    background: qlineargradient(\n"
"        x1:0, y1:0,\n"
"        x2:0, y2:1,\n"
"        stop:0 #121a18,\n"
"        stop:0.5 #0b1412,\n"
"        stop:1 #060b0a\n"
"    );\n"
"    border-right: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 0px;\n"
"}")
        self.verticalLayout_23 = QVBoxLayout(self.widget_2)
        self.verticalLayout_23.setSpacing(10)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.verticalLayout_23.setContentsMargins(10, 10, 10, 10)
        self.widget_29 = QWidget(self.widget_2)
        self.widget_29.setObjectName(u"widget_29")
        self.verticalLayout_24 = QVBoxLayout(self.widget_29)
        self.verticalLayout_24.setSpacing(0)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.frame_7 = QFrame(self.widget_29)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_36 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_36.setSpacing(0)
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.horizontalLayout_36.setContentsMargins(0, 0, 0, 0)
        self.widget_24 = QWidget(self.frame_7)
        self.widget_24.setObjectName(u"widget_24")
        self.horizontalLayout_37 = QHBoxLayout(self.widget_24)
        self.horizontalLayout_37.setSpacing(0)
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.horizontalLayout_37.setContentsMargins(0, 0, 0, 0)
        self.pushButton_7 = QPushButton(self.widget_24)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setStyleSheet(u"QPushButton {\n"
"    background-color: transparent;\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_7.setIcon(icon7)
        self.pushButton_7.setIconSize(QSize(24, 24))
        self.pushButton_7.setCheckable(True)

        self.horizontalLayout_37.addWidget(self.pushButton_7, 0, Qt.AlignLeft|Qt.AlignTop)


        self.horizontalLayout_36.addWidget(self.widget_24, 0, Qt.AlignLeft)

        self.widget_25 = QWidget(self.frame_7)
        self.widget_25.setObjectName(u"widget_25")
        self.horizontalLayout_38 = QHBoxLayout(self.widget_25)
        self.horizontalLayout_38.setSpacing(0)
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.horizontalLayout_38.setContentsMargins(0, 0, -1, 0)
        self.label_10 = QLabel(self.widget_25)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setStyleSheet(u"QLabel {\n"
"   font-family: \"Inter\";\n"
"    font-size: 30px;\n"
"    font-weight: 600;\n"
"    letter-spacing: 2px;\n"
"    color: #c4ffe4;\n"
"    background: transparent;\n"
"}\n"
"")

        self.horizontalLayout_38.addWidget(self.label_10, 0, Qt.AlignHCenter)


        self.horizontalLayout_36.addWidget(self.widget_25, 0, Qt.AlignHCenter|Qt.AlignTop)

        self.widget_26 = QWidget(self.frame_7)
        self.widget_26.setObjectName(u"widget_26")
        self.verticalLayout_22 = QVBoxLayout(self.widget_26)
        self.verticalLayout_22.setSpacing(0)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_22.setContentsMargins(0, 0, -1, 0)
        self.pushButton_38 = QPushButton(self.widget_26)
        self.pushButton_38.setObjectName(u"pushButton_38")
        self.pushButton_38.setStyleSheet(u"QPushButton {\n"
"    background:transparent;\n"
"border:2px solid #00ff88;\n"
"border-radius:10px\n"
"\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}")
        self.pushButton_38.setIcon(icon8)
        self.pushButton_38.setIconSize(QSize(25, 25))

        self.verticalLayout_22.addWidget(self.pushButton_38, 0, Qt.AlignRight|Qt.AlignTop)


        self.horizontalLayout_36.addWidget(self.widget_26, 0, Qt.AlignRight)


        self.verticalLayout_24.addWidget(self.frame_7)

        self.widget_30 = QWidget(self.widget_29)
        self.widget_30.setObjectName(u"widget_30")
        self.widget_30.setStyleSheet(u" QLabel{  background-color:transparent;\n"
"    color:#7cffb2;\n"
"    font-size:10px\n"
"}")
        self.verticalLayout_27 = QVBoxLayout(self.widget_30)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.label_25 = QLabel(self.widget_30)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setStyleSheet(u"")

        self.verticalLayout_27.addWidget(self.label_25, 0, Qt.AlignHCenter)

        self.label_26 = QLabel(self.widget_30)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setStyleSheet(u"")

        self.verticalLayout_27.addWidget(self.label_26, 0, Qt.AlignHCenter)

        self.label_27 = QLabel(self.widget_30)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setStyleSheet(u"")

        self.verticalLayout_27.addWidget(self.label_27, 0, Qt.AlignHCenter)


        self.verticalLayout_24.addWidget(self.widget_30)


        self.verticalLayout_23.addWidget(self.widget_29)

        self.widget_28 = QWidget(self.widget_2)
        self.widget_28.setObjectName(u"widget_28")
        self.widget_28.setStyleSheet(u"#widget_28{\n"
"border: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 10px;\n"
"\n"
"}")
        self.verticalLayout_28 = QVBoxLayout(self.widget_28)
        self.verticalLayout_28.setSpacing(0)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.verticalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.label_32 = QLabel(self.widget_28)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setStyleSheet(u" QLabel{  background-color:transparent;\n"
"    color:#7cffb2;\n"
"    font-size:16px;\n"
"font-weight:bold;\n"
"\n"
"}")

        self.verticalLayout_28.addWidget(self.label_32, 0, Qt.AlignHCenter)

        self.widget_31 = QWidget(self.widget_28)
        self.widget_31.setObjectName(u"widget_31")
        self.horizontalLayout_39 = QHBoxLayout(self.widget_31)
        self.horizontalLayout_39.setSpacing(15)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.horizontalLayout_39.setContentsMargins(10, 0, 0, 0)
        self.label_34 = QLabel(self.widget_31)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setPixmap(QPixmap(u":/icons/mail.svg"))

        self.horizontalLayout_39.addWidget(self.label_34)

        self.label_35 = QLabel(self.widget_31)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setStyleSheet(u" QLabel{  background-color:transparent;\n"
"    color:#7cffb2;\n"
"    font-size:14px;\n"
"font-weight:200;\n"
"}")

        self.horizontalLayout_39.addWidget(self.label_35)

        self.horizontalLayout_39.setStretch(1, 1)

        self.verticalLayout_28.addWidget(self.widget_31)

        self.widget_32 = QWidget(self.widget_28)
        self.widget_32.setObjectName(u"widget_32")
        self.horizontalLayout_41 = QHBoxLayout(self.widget_32)
        self.horizontalLayout_41.setSpacing(15)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.horizontalLayout_41.setContentsMargins(10, 0, 0, 0)
        self.label_33 = QLabel(self.widget_32)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setPixmap(QPixmap(u":/icons/phone-call.svg"))

        self.horizontalLayout_41.addWidget(self.label_33)

        self.label_36 = QLabel(self.widget_32)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setStyleSheet(u" QLabel{  background-color:transparent;\n"
"    color:#7cffb2;\n"
"    font-size:14px;\n"
"font-weight:200;\n"
"}")

        self.horizontalLayout_41.addWidget(self.label_36)

        self.horizontalLayout_41.setStretch(1, 1)

        self.verticalLayout_28.addWidget(self.widget_32)


        self.verticalLayout_23.addWidget(self.widget_28)

        self.widget_27 = QWidget(self.widget_2)
        self.widget_27.setObjectName(u"widget_27")
        self.widget_27.setStyleSheet(u"#widget_27{\n"
"border: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 10px;\n"
"}\n"
"QLineEdit{\n"
"border: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 5px\n"
" \n"
"\n"
"}\n"
" QLabel{  background-color:transparent;\n"
"    color:#7cffb2;\n"
"    font-size:10px;\n"
"font-weight:200;\n"
"}")
        self.verticalLayout_29 = QVBoxLayout(self.widget_27)
        self.verticalLayout_29.setSpacing(0)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.widget_33 = QWidget(self.widget_27)
        self.widget_33.setObjectName(u"widget_33")
        self.verticalLayout_30 = QVBoxLayout(self.widget_33)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.label_28 = QLabel(self.widget_33)
        self.label_28.setObjectName(u"label_28")

        self.verticalLayout_30.addWidget(self.label_28)

        self.lineEdit_2 = QLineEdit(self.widget_33)
        self.lineEdit_2.setObjectName(u"lineEdit_2")

        self.verticalLayout_30.addWidget(self.lineEdit_2)


        self.verticalLayout_29.addWidget(self.widget_33)

        self.widget_34 = QWidget(self.widget_27)
        self.widget_34.setObjectName(u"widget_34")
        self.verticalLayout_31 = QVBoxLayout(self.widget_34)
        self.verticalLayout_31.setObjectName(u"verticalLayout_31")
        self.label_31 = QLabel(self.widget_34)
        self.label_31.setObjectName(u"label_31")

        self.verticalLayout_31.addWidget(self.label_31)

        self.lineEdit_4 = QLineEdit(self.widget_34)
        self.lineEdit_4.setObjectName(u"lineEdit_4")

        self.verticalLayout_31.addWidget(self.lineEdit_4)


        self.verticalLayout_29.addWidget(self.widget_34)

        self.widget_35 = QWidget(self.widget_27)
        self.widget_35.setObjectName(u"widget_35")
        self.verticalLayout_32 = QVBoxLayout(self.widget_35)
        self.verticalLayout_32.setObjectName(u"verticalLayout_32")
        self.label_30 = QLabel(self.widget_35)
        self.label_30.setObjectName(u"label_30")

        self.verticalLayout_32.addWidget(self.label_30)

        self.lineEdit_3 = QLineEdit(self.widget_35)
        self.lineEdit_3.setObjectName(u"lineEdit_3")

        self.verticalLayout_32.addWidget(self.lineEdit_3)


        self.verticalLayout_29.addWidget(self.widget_35)

        self.widget_36 = QWidget(self.widget_27)
        self.widget_36.setObjectName(u"widget_36")
        self.horizontalLayout_42 = QHBoxLayout(self.widget_36)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.horizontalLayout_42.setContentsMargins(-1, -1, -1, 15)
        self.widget_38 = QWidget(self.widget_36)
        self.widget_38.setObjectName(u"widget_38")
        self.horizontalLayout_44 = QHBoxLayout(self.widget_38)
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.horizontalLayout_44.setContentsMargins(-1, -1, 0, -1)
        self.widget_37 = QWidget(self.widget_38)
        self.widget_37.setObjectName(u"widget_37")
        self.horizontalLayout_43 = QHBoxLayout(self.widget_37)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.pushButton_42 = QPushButton(self.widget_37)
        self.pushButton_42.setObjectName(u"pushButton_42")
        self.pushButton_42.setStyleSheet(u"QPushButton{\n"
"border: 1px solid rgba(0, 255, 136, 120);\n"
"    border-radius: 5px;\n"
"color:#7cffb2;\n"
"font-size:16px;\n"
"\n"
"\n"
"}\n"
"QPushButton:hover{\n"
" background: rgba(156,214,197,0.06);\n"
" border-radius: 6px;\n"
" color: #00ff88;\n"
"}\n"
"")

        self.horizontalLayout_43.addWidget(self.pushButton_42)


        self.horizontalLayout_44.addWidget(self.widget_37, 0, Qt.AlignHCenter)


        self.horizontalLayout_42.addWidget(self.widget_38)

        self.widget_39 = QWidget(self.widget_36)
        self.widget_39.setObjectName(u"widget_39")
        self.horizontalLayout_45 = QHBoxLayout(self.widget_39)
        self.horizontalLayout_45.setSpacing(20)
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.horizontalLayout_45.setContentsMargins(0, 0, 20, 0)
        self.label_29 = QLabel(self.widget_39)
        self.label_29.setObjectName(u"label_29")
        self.label_29.setPixmap(QPixmap(u":/icons/twitter.svg"))

        self.horizontalLayout_45.addWidget(self.label_29, 0, Qt.AlignRight)

        self.label_37 = QLabel(self.widget_39)
        self.label_37.setObjectName(u"label_37")
        self.label_37.setPixmap(QPixmap(u":/icons/linkedin.svg"))

        self.horizontalLayout_45.addWidget(self.label_37, 0, Qt.AlignRight)

        self.label_38 = QLabel(self.widget_39)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setPixmap(QPixmap(u":/icons/instagram.svg"))

        self.horizontalLayout_45.addWidget(self.label_38, 0, Qt.AlignRight)


        self.horizontalLayout_42.addWidget(self.widget_39)

        self.horizontalLayout_42.setStretch(0, 1)

        self.verticalLayout_29.addWidget(self.widget_36)


        self.verticalLayout_23.addWidget(self.widget_27)

        self.verticalLayout_23.setStretch(1, 1)
        self.verticalLayout_23.setStretch(2, 1)

        self.horizontalLayout_19.addWidget(self.widget_2)

        self.stackedWidget.addWidget(self.contactus)

        self.horizontalLayout.addWidget(self.stackedWidget)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        self.pushButton_3.toggled.connect(self.smallmenu.setVisible)
        self.pushButton_7.toggled.connect(self.smallmenu.setVisible)
        self.pushButton_5.toggled.connect(self.smallmenu.setVisible)
        self.pushButton_6.toggled.connect(self.smallmenu.setVisible)
        self.pushButton_39.toggled.connect(self.smallmenu.setVisible)
        self.pushButton.toggled.connect(self.smallmenu.setVisible)
        self.pushButton_3.toggled.connect(self.leftmenu.setHidden)
        self.pushButton_6.toggled.connect(self.leftmenu.setHidden)
        self.pushButton_39.toggled.connect(self.leftmenu.setHidden)
        self.pushButton_17.toggled.connect(self.pushButton_41.setChecked)
        self.pushButton_35.toggled.connect(self.pushButton_27.setChecked)
        self.pushButton_32.toggled.connect(self.pushButton_26.setChecked)
        self.pushButton_36.toggled.connect(self.pushButton_28.setChecked)
        self.pushButton_7.toggled.connect(self.leftmenu.setHidden)
        self.pushButton_25.toggled.connect(self.pushButton_31.setChecked)
        self.pushButton_5.toggled.connect(self.leftmenu.setHidden)
        self.pushButton_31.toggled.connect(self.pushButton_25.setChecked)
        self.pushButton_26.toggled.connect(self.pushButton_32.setChecked)
        self.pushButton_27.toggled.connect(self.pushButton_35.setChecked)
        self.pushButton_16.toggled.connect(self.pushButton_29.setChecked)
        self.pushButton.toggled.connect(self.leftmenu.setHidden)
        self.pushButton_29.toggled.connect(self.pushButton_16.setChecked)
        self.pushButton_28.toggled.connect(self.pushButton_36.setChecked)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.pushButton_16.setText("")
        self.pushButton_17.setText("")
        self.pushButton_25.setText("")
        self.pushButton_26.setText("")
        self.pushButton_27.setText("")
        self.pushButton_28.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"SENSOR  EXPLORER", None))
        self.pushButton_29.setText(QCoreApplication.translate("MainWindow", u"Dashboard", None))
        self.pushButton_41.setText(QCoreApplication.translate("MainWindow", u"Sensor Library", None))
        self.pushButton_31.setText(QCoreApplication.translate("MainWindow", u"Playground", None))
        self.pushButton_32.setText(QCoreApplication.translate("MainWindow", u" Settings", None))
        self.pushButton_35.setText(QCoreApplication.translate("MainWindow", u"About Us", None))
        self.pushButton_36.setText(QCoreApplication.translate("MainWindow", u"Contact Us", None))
        self.pushButton.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"SENSOR LIBRARY", None))
        self.pushButton_2.setText("")
        self.label_2.setText("")
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Search Sensors...", None))
        self.pushButton_9.setText(QCoreApplication.translate("MainWindow", u"Distance", None))
        self.pushButton_10.setText(QCoreApplication.translate("MainWindow", u"Motion", None))
        self.pushButton_11.setText(QCoreApplication.translate("MainWindow", u"Enviroment ", None))
        self.pushButton_12.setText(QCoreApplication.translate("MainWindow", u"Proximity", None))
        self.pushButton_13.setText(QCoreApplication.translate("MainWindow", u"Light", None))
        self.pushButton_14.setText(QCoreApplication.translate("MainWindow", u"Others", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"LDR Sensor", None))
        self.pushButton_19.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_14.setText("")
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"IR Sensor", None))
        self.pushButton_22.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_20.setText("")
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"Accelerometer", None))
        self.pushButton_23.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_22.setText("")
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"Gyroscope", None))
        self.pushButton_24.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_24.setText("")
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Gas Sensor", None))
        self.pushButton_20.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_16.setText("")
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Temp And Humidity ", None))
        self.pushButton_18.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_12.setText("")
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Sound Sensor", None))
        self.pushButton_21.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_18.setText("")
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Ultrasonic Sensor ", None))
        self.pushButton_15.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_5.setText("")
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"Potentiometer", None))
        self.pushButton_33.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_42.setText("")
        self.label_43.setText(QCoreApplication.translate("MainWindow", u"Bump Sensor ", None))
        self.pushButton_34.setText(QCoreApplication.translate("MainWindow", u"Explore", None))
        self.label_44.setText("")
        self.pushButton_6.setText("")
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"DASHBOARD", None))
        self.pushButton_37.setText("")
        self.pushButton_3.setText("")
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"DASHBOARD", None))
        self.pushButton_4.setText("")
        self.pushButton_39.setText("")
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"SETTINGS", None))
        self.pushButton_40.setText("")
        self.pushButton_5.setText("")
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"ABOUT US", None))
        self.pushButton_8.setText("")
        self.pushButton_7.setText("")
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"   CONTACT US ", None))
        self.pushButton_38.setText("")
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"Get In Touch", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"Have questions or need support? Reach out to us through ", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"the following means or fill in the contact form below.", None))
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"Contact Details", None))
        self.label_34.setText("")
        self.label_35.setText(QCoreApplication.translate("MainWindow", u"sensorexplorer@gmail.com", None))
        self.label_33.setText("")
        self.label_36.setText(QCoreApplication.translate("MainWindow", u"+91", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Your Name ", None))
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"Your Email", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"Your Message ", None))
        self.pushButton_42.setText(QCoreApplication.translate("MainWindow", u"Send Message", None))
        self.label_29.setText("")
        self.label_37.setText("")
        self.label_38.setText("")
    # retranslateUi

