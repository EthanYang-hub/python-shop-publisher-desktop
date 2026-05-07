import json
import time

from PyQt5 import QtCore, QtGui, QtWidgets
import re
import httpBiz
from threading import Thread
from PyQt5.Qt import *
import 抖店管家界面 as jm
import data as datacfg


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.setFixedSize(692, 478)
        self.selfWindow = MainWindow
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.tabWidget = QtWidgets.QTabWidget(self.centralwidget)
        self.tabWidget.setGeometry(QtCore.QRect(0, 0, 791, 561))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        self.tabWidget.setFont(font)
        self.tabWidget.setStyleSheet("background-color:white;color:4f4f4f;")
        self.tabWidget.setObjectName("tabWidget")
        self.tab = QtWidgets.QWidget()
        self.tab.setObjectName("tab")
        self.label = QtWidgets.QLabel(self.tab)
        self.label.setGeometry(QtCore.QRect(100, 70, 71, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.login_phone = QtWidgets.QLineEdit(self.tab)
        self.login_phone.setGeometry(QtCore.QRect(180, 69, 401, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.login_phone.setFont(font)
        self.login_phone.setStyleSheet("border:1px solid lightgray;border-radius:5px;")
        self.login_phone.setObjectName("login_phone")
        self.label_2 = QtWidgets.QLabel(self.tab)
        self.label_2.setGeometry(QtCore.QRect(100, 150, 71, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.login_code = QtWidgets.QLineEdit(self.tab)
        self.login_code.setGeometry(QtCore.QRect(180, 150, 261, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.login_code.setFont(font)
        self.login_code.setStyleSheet("border:1px solid lightgray;border-radius:5px;")
        self.login_code.setObjectName("login_code")
        self.login_getcode = QtWidgets.QPushButton(self.tab)
        self.login_getcode.setGeometry(QtCore.QRect(460, 150, 121, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.login_getcode.setFont(font)
        self.login_getcode.setStyleSheet("border:none;background-color:#467AF3;color:white;border-radius:5px;")
        self.login_getcode.setObjectName("login_getcode")
        self.login_loginbtn = QtWidgets.QPushButton(self.tab)
        self.login_loginbtn.setGeometry(QtCore.QRect(180, 250, 401, 41))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        self.login_loginbtn.setFont(font)
        self.login_loginbtn.setStyleSheet("border:none;background-color:#467AF3;color:white;border-radius:5px;")
        self.login_loginbtn.setObjectName("login_loginbtn")
        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QtWidgets.QWidget()
        self.tab_2.setObjectName("tab_2")
        self.register_registerbtn = QtWidgets.QPushButton(self.tab_2)
        self.register_registerbtn.setGeometry(QtCore.QRect(180, 251, 401, 41))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        self.register_registerbtn.setFont(font)
        self.register_registerbtn.setStyleSheet("border:none;background-color:green;color:white;border-radius:5px;")
        self.register_registerbtn.setObjectName("register_registerbtn")
        self.register_phone = QtWidgets.QLineEdit(self.tab_2)
        self.register_phone.setGeometry(QtCore.QRect(180, 70, 401, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.register_phone.setFont(font)
        self.register_phone.setStyleSheet("border:1px solid lightgray;border-radius:5px;")
        self.register_phone.setObjectName("register_phone")
        self.label_3 = QtWidgets.QLabel(self.tab_2)
        self.label_3.setGeometry(QtCore.QRect(100, 71, 71, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.label_4 = QtWidgets.QLabel(self.tab_2)
        self.label_4.setGeometry(QtCore.QRect(100, 151, 71, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        self.label_4.setFont(font)
        self.label_4.setObjectName("label_4")
        self.register_code = QtWidgets.QLineEdit(self.tab_2)
        self.register_code.setGeometry(QtCore.QRect(180, 151, 261, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.register_code.setFont(font)
        self.register_code.setStyleSheet("border:1px solid lightgray;border-radius:5px;")
        self.register_code.setObjectName("register_code")
        self.register_getcode = QtWidgets.QPushButton(self.tab_2)
        self.register_getcode.setGeometry(QtCore.QRect(460, 151, 121, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.register_getcode.setFont(font)
        self.register_getcode.setStyleSheet("border:none;background-color:#467AF3;color:white;border-radius:5px;")
        self.register_getcode.setObjectName("register_getcode")
        self.tabWidget.addTab(self.tab_2, "")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 692, 23))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.tabWidget.setCurrentIndex(0)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        self.addEvent()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "登录"))
        self.label.setText(_translate("MainWindow", "手机号:"))
        self.label_2.setText(_translate("MainWindow", "验证码:"))
        self.login_getcode.setText(_translate("MainWindow", "获取验证码"))
        self.login_loginbtn.setText(_translate("MainWindow", "登录"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), _translate("MainWindow", "登录"))
        self.register_registerbtn.setText(_translate("MainWindow", "注册"))
        self.label_3.setText(_translate("MainWindow", "手机号:"))
        self.label_4.setText(_translate("MainWindow", "验证码:"))
        self.register_getcode.setText(_translate("MainWindow", "获取验证码"))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), _translate("MainWindow", "注册"))

    def addEvent(self):
        self.login_getcode.clicked.connect(self.get_login_verify_code)
        self.login_loginbtn.clicked.connect(self.login)
        self.register_getcode.clicked.connect(self.get_register_verify_code)
        self.register_registerbtn.clicked.connect(self.register)

    def get_phone(self, content):
        if not content:
            return ''
        patten = re.compile(r'0?(13|14|15|18|17)[0-9]{9}')
        phone_list = content.split(';')
        phones = ''
        for phone in phone_list:
            s = patten.search(phone)
            if s and s.group():
                phones += s.group() + ';'
        return phones

    def get_login_verify_code(self):
        phone = self.login_phone.text().strip()
        if not phone:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '手机号不能为空！').exec_()
            return
        res = self.get_phone(phone)
        if not res:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '请填入正确格式的号！').exec_()
            return
        succ, msg = httpBiz.get_verify_code(phone, 'L')
        if not succ:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', msg).exec_()
            return

        self.th = CountDownTh()
        self.th.result_th.connect(self.loginCountDownResult)
        self.th.end_th.connect(self.loginCountDownEnd)
        self.th.start()

    def login(self):
        phone = self.login_phone.text().strip()
        if not phone:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '手机号不能为空！').exec_()
            return
        res = self.get_phone(phone)
        if not res:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '请填入正确格式的号！').exec_()
            return
        code = self.login_code.text().strip()
        if not code:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '验证码不能为空！').exec_()
            return
        succ, data = httpBiz.login(phone, code)
        if not succ:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', data).exec_()
            return
        # datacfg.set_val('userinfo', json.dumps(data))
        self.mainWindow = QMainWindow()
        self.ui = jm.Ui_MainWindow()
        self.ui.setupUi(self.mainWindow, data)
        self.center(self.mainWindow)
        self.mainWindow.setWindowIcon(QIcon("icon/logo.ico"))
        self.mainWindow.show()
        self.selfWindow.close()

    def get_register_verify_code(self):
        phone = self.register_phone.text().strip()
        if not phone:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '手机号不能为空！').exec_()
            return
        res = self.get_phone(phone)
        if not res:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '请填入正确格式的号！').exec_()
            return
        succ, msg = httpBiz.get_verify_code(phone, 'R')
        if not succ:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', msg).exec_()
            return

        self.th = CountDownTh()
        self.th.result_th.connect(self.registerCountDownResult)
        self.th.end_th.connect(self.registerCountDownEnd)
        self.th.start()

    def register(self):
        phone = self.register_phone.text().strip()
        if not phone:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '手机号不能为空！').exec_()
            return
        res = self.get_phone(phone)
        if not res:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '请填入正确格式的号！').exec_()
            return
        code = self.register_code.text().strip()
        if not code:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '验证码不能为空！').exec_()
            return
        succ, data = httpBiz.register(phone, code)
        if not succ:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', data).exec_()
            return
        QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '注册成功！').exec_()

    def loginCountDownEnd(self):
        self.login_getcode.setStyleSheet("border:none;background-color:#467AF3;color:white;border-radius:5px;")
        self.login_getcode.setText('获取验证码')
        self.login_getcode.setEnabled(True)

    def loginCountDownResult(self, idx):
        self.login_getcode.setText(str(idx))
        self.login_getcode.setStyleSheet(
            "border:1px solid lightgray;background-color:white;color:gray;border-radius:5px;")
        self.login_getcode.setDisabled(True)

    def registerCountDownEnd(self):
        self.register_getcode.setStyleSheet("border:none;background-color:#467AF3;color:white;border-radius:5px;")
        self.register_getcode.setText('获取验证码')
        self.register_getcode.setEnabled(True)

    def registerCountDownResult(self, idx):
        self.register_getcode.setText(str(idx))
        self.register_getcode.setStyleSheet(
            "border:1px solid lightgray;background-color:white;color:gray;border-radius:5px;")
        self.register_getcode.setDisabled(True)

    def center(self, mainWindow):
        # 获取屏幕坐标系
        screen = QDesktopWidget().screenGeometry()
        # 获取窗口坐标系
        size = mainWindow.geometry()
        newLeft = int((screen.width() - size.width()) / 2)
        newTop = int((screen.height() - size.height()) / 2)
        mainWindow.move(newLeft, newTop)


class CountDownTh(QThread):
    def __int__(self):
        super(CountDownTh, self).__init__()

    result_th = pyqtSignal(str)
    end_th = pyqtSignal()

    def run(self):
        idx = 60
        while True:
            self.result_th.emit(str(idx))
            time.sleep(1)
            idx -= 1
            if idx <= 0:
                break
        self.end_th.emit()
