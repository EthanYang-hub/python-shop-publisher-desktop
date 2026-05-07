import datetime
import sys

from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication, QMainWindow, QDesktopWidget
from PyQt5 import QtCore
import 抖店管家界面 as jm
import 登录界面 as dl
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QGuiApplication

from PyQt5.QtCore import Qt
import os
import httpBiz


def center(mainWindow):
    # 获取屏幕坐标系
    screen = QDesktopWidget().screenGeometry()
    # 获取窗口坐标系
    size = mainWindow.geometry()
    newLeft = int((screen.width() - size.width()) / 2)
    newTop = int((screen.height() - size.height()) / 2)
    mainWindow.move(newLeft, newTop)


test = False

if __name__ == '__main__':
    # import gevent
    # from gevent import monkey
    #
    # monkey.patch_all()

    # 适应高DPI设备
    # QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)

    # 解决图片在不同分辨率显示模糊问题
    # QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)
    # 解决软件不同缩放问题
    # QApplication.setHighDpiScaleFactorRoundingPolicy(Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)

    app = QApplication(sys.argv)

    if test:
        succ, data = httpBiz.refreshUser('17688538499')
        mainWindow = QMainWindow()
        ui = jm.Ui_MainWindow()
        ui.setupUi(mainWindow, data)
        center(mainWindow)

        mainWindow.setWindowIcon(QIcon("icon/logo.ico"))
        mainWindow.show()
    else:
        loginWindow = QMainWindow()
        loginui = dl.Ui_MainWindow()
        loginui.setupUi(loginWindow)
        center(loginWindow)
        loginWindow.setWindowIcon(QIcon("icon/logo.ico"))
        loginWindow.show()

    sys.exit(app.exec_())
