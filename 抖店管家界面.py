import datetime
import json
import os.path

from PyQt5 import QtCore, QtGui, QtWidgets
import httpBiz
from threading import Thread
import requests
from PyQt5.Qt import *
import 商品编辑界面 as spjm
from urllib import parse
from PyQt5.QtGui import QMovie
import data
import 新建模版 as xjjm
import 卡密界面 as kmjm


class Ui_MainWindow(object):
    def __init__(self):
        self.goods_list = []
        self.selfWindow = None

    def setupUi(self, MainWindow, user):
        self.user = user
        MainWindow.setObjectName("MainWindow")
        MainWindow.setFixedSize(1856, 1052)
        self.selfWindow = MainWindow
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(0, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(0, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(120, 120, 120))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Window, brush)
        MainWindow.setPalette(palette)
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        MainWindow.setFont(font)
        MainWindow.setStyleSheet("")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setStyleSheet("background-color: white;")
        self.centralwidget.setObjectName("centralwidget")
        self.menu_widget = QtWidgets.QWidget(self.centralwidget)
        self.menu_widget.setGeometry(QtCore.QRect(0, 0, 231, 991))
        self.menu_widget.setStyleSheet("background-color: rgb(248, 248, 248);\n"
                                       "")
        self.menu_widget.setObjectName("menu_widget")
        self.label = QtWidgets.QLabel(self.menu_widget)
        self.label.setGeometry(QtCore.QRect(45, 30, 101, 25))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.label.setStyleSheet("color:#4F4F4F;")
        self.label.setScaledContents(False)
        self.label.setObjectName("label")
        self.menu_account_btn = QtWidgets.QPushButton(self.menu_widget)
        self.menu_account_btn.setGeometry(QtCore.QRect(10, 65, 211, 40))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(13)
        self.menu_account_btn.setFont(font)
        self.menu_account_btn.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.menu_account_btn.setStyleSheet("text-align: left;\n"
                                            "color:white;\n"
                                            "border:none;\n"
                                            "background-color:blue;\n"
                                            "padding-left:20px;\n"
                                            "border-radius:6px;")
        self.menu_account_btn.setObjectName("menu_account_btn")
        self.label_2 = QtWidgets.QLabel(self.menu_widget)
        self.label_2.setGeometry(QtCore.QRect(45, 120, 101, 25))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet("color:#4F4F4F;")
        self.label_2.setObjectName("label_2")
        self.menu_upload_btn = QtWidgets.QPushButton(self.menu_widget)
        self.menu_upload_btn.setGeometry(QtCore.QRect(10, 160, 211, 40))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(13)
        self.menu_upload_btn.setFont(font)
        self.menu_upload_btn.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.menu_upload_btn.setStyleSheet("text-align: left;\n"
                                           "color:#4F4F4F;\n"
                                           "border:none;\n"
                                           "background-color:none;\n"
                                           "padding-left:20px;\n"
                                           "border-radius:6px;")
        self.menu_upload_btn.setObjectName("menu_upload_btn")

        self.menu_template_btn = QtWidgets.QPushButton(self.menu_widget)
        self.menu_template_btn.setGeometry(QtCore.QRect(10, 200, 211, 40))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(13)
        self.menu_template_btn.setFont(font)
        self.menu_template_btn.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.menu_template_btn.setStyleSheet("text-align: left;\n"
                                             "color:#4F4F4F;\n"
                                             "border:none;\n"
                                             "background-color:none;\n"
                                             "padding-left:20px;\n"
                                             "border-radius:6px;")
        self.menu_template_btn.setObjectName("menu_template_btn")
        self.menu_template_btn.setText('任务模版')

        self.label_3 = QtWidgets.QLabel(self.menu_widget)
        self.label_3.setGeometry(QtCore.QRect(45, 300, 101, 25))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label_3.setFont(font)
        self.label_3.setStyleSheet("color:#4F4F4F;")
        self.label_3.setObjectName("label_3")
        self.label_6 = QtWidgets.QLabel(self.menu_widget)
        self.label_6.setGeometry(QtCore.QRect(14, 30, 25, 25))
        self.label_6.setText("")
        self.label_6.setPixmap(QtGui.QPixmap("icon/user1.png"))
        self.label_6.setScaledContents(True)
        self.label_6.setObjectName("label_6")
        self.label_7 = QtWidgets.QLabel(self.menu_widget)
        self.label_7.setGeometry(QtCore.QRect(14, 120, 25, 25))
        self.label_7.setText("")
        self.label_7.setPixmap(QtGui.QPixmap("icon/file.png"))
        self.label_7.setScaledContents(True)
        self.label_7.setObjectName("label_7")
        self.label_8 = QtWidgets.QLabel(self.menu_widget)
        self.label_8.setGeometry(QtCore.QRect(10, 300, 25, 25))
        self.label_8.setText("")
        self.label_8.setPixmap(QtGui.QPixmap("icon/set.png"))
        self.label_8.setScaledContents(True)
        self.label_8.setObjectName("label_8")
        self.menu_pubulish_shop_btn = QtWidgets.QPushButton(self.menu_widget)
        self.menu_pubulish_shop_btn.setGeometry(QtCore.QRect(10, 240, 211, 40))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(13)
        self.menu_pubulish_shop_btn.setFont(font)
        self.menu_pubulish_shop_btn.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.menu_pubulish_shop_btn.setStyleSheet("text-align: left;\n"
                                                  "color:#4F4F4F;\n"
                                                  "border:none;\n"
                                                  "background-color:none;\n"
                                                  "padding-left:20px;\n"
                                                  "border-radius:6px;")
        self.menu_pubulish_shop_btn.setObjectName("menu_pubulish_shop_btn")
        self.menu_filter_btn = QtWidgets.QPushButton(self.menu_widget)
        self.menu_filter_btn.setGeometry(QtCore.QRect(10, 340, 211, 40))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(13)
        self.menu_filter_btn.setFont(font)
        self.menu_filter_btn.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.menu_filter_btn.setStyleSheet("text-align: left;\n"
                                           "color:#4F4F4F;\n"
                                           "border:none;\n"
                                           "background-color:none;\n"
                                           "padding-left:20px;\n"
                                           "border-radius:6px;")
        self.menu_filter_btn.setObjectName("menu_filter_btn")
        self.menu_clear_btn = QtWidgets.QPushButton(self.menu_widget)
        self.menu_clear_btn.setGeometry(QtCore.QRect(10, 380, 211, 40))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(13)
        self.menu_clear_btn.setFont(font)
        self.menu_clear_btn.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.menu_clear_btn.setStyleSheet("text-align: left;\n"
                                          "color:#4F4F4F;\n"
                                          "border:none;\n"
                                          "background-color:none;\n"
                                          "padding-left:20px;\n"
                                          "border-radius:6px;")
        self.menu_clear_btn.setObjectName("menu_clear_btn")
        self.account_widget = QtWidgets.QWidget(self.centralwidget)
        self.account_widget.setEnabled(True)
        self.account_widget.setGeometry(QtCore.QRect(230, 30, 1621, 961))
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(0, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(0, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(120, 120, 120))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Window, brush)
        self.account_widget.setPalette(palette)
        self.account_widget.setStyleSheet("background-color:white;")
        self.account_widget.setObjectName("account_widget")
        self.add_account_btn = QtWidgets.QPushButton(self.account_widget)
        self.add_account_btn.setGeometry(QtCore.QRect(30, 20, 121, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.add_account_btn.setFont(font)
        self.add_account_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.add_account_btn.setStyleSheet("color:#4F4F4F;\n"
                                           "border:1px solid #e0e0e0;\n"
                                           "border-radius:2px;")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("icon/add_account.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.add_account_btn.setIcon(icon)
        self.add_account_btn.setObjectName("add_account_btn")
        self.account_table = QtWidgets.QTableWidget(self.account_widget)
        self.account_table.setGeometry(QtCore.QRect(0, 60, 1621, 901))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.account_table.setFont(font)
        self.account_table.setStyleSheet("border:1px solid #e0e0e0;\n"
                                         "border-radius:5px;")
        self.account_table.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.account_table.setRowCount(1)
        self.account_table.setColumnCount(9)
        self.account_table.setObjectName("account_table")

        for i in range(9):
            if i > 0:
                item = QtWidgets.QTableWidgetItem()
                item.setTextAlignment(QtCore.Qt.AlignCenter)
                brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
                brush.setStyle(QtCore.Qt.SolidPattern)
                item.setBackground(brush)
                item.setFlags(
                    QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
                self.account_table.setItem(0, i, item)

        self.account_table.horizontalHeader().setVisible(False)
        # self.account_table.horizontalHeader().setDefaultSectionSize(205)
        self.account_table.verticalHeader().setVisible(False)
        self.account_table.verticalHeader().setDefaultSectionSize(40)
        self.account_table.verticalHeader().setMinimumSectionSize(40)

        self.account_table.setColumnWidth(0, 80)
        self.account_table.setColumnWidth(1, 80)
        self.account_table.setColumnWidth(2, 250)
        self.account_table.setColumnWidth(3, 250)
        self.account_table.setColumnWidth(4, 200)
        self.account_table.setColumnWidth(5, 150)
        self.account_table.setColumnWidth(6, 150)
        self.account_table.setColumnWidth(7, 200)
        self.account_table.setColumnWidth(8, 260)
        # self.account_table.setColumnWidth(9, 100)

        self.del_account_btn = QtWidgets.QPushButton(self.account_widget)
        self.del_account_btn.setGeometry(QtCore.QRect(170, 20, 121, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.del_account_btn.setFont(font)
        self.del_account_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.del_account_btn.setStyleSheet("color:#4F4F4F;\n"
                                           "border:1px solid #e0e0e0;\n"
                                           "border-radius:2px;")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("icon/del_account.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.del_account_btn.setIcon(icon1)
        self.del_account_btn.setObjectName("del_account_btn")
        self.refresh_shop_btn = QtWidgets.QPushButton(self.account_widget)
        self.refresh_shop_btn.setGeometry(QtCore.QRect(310, 20, 121, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.refresh_shop_btn.setFont(font)
        self.refresh_shop_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.refresh_shop_btn.setStyleSheet("color:#4F4F4F;\n"
                                            "border:1px solid #e0e0e0;\n"
                                            "border-radius:2px;")
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap("icon/refresh_account.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.refresh_shop_btn.setIcon(icon2)
        self.refresh_shop_btn.setObjectName("refresh_shop_btn")
        self.status_widget = QtWidgets.QWidget(self.centralwidget)
        self.status_widget.setGeometry(QtCore.QRect(230, 0, 1621, 31))
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(0, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(0, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(120, 120, 120))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(248, 248, 248))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Window, brush)
        self.status_widget.setPalette(palette)
        self.status_widget.setStyleSheet("background-color: rgb(248, 248, 248);")
        self.status_widget.setObjectName("status_widget")

        self.updateCardBtn = QtWidgets.QPushButton(self.status_widget)
        self.updateCardBtn.setGeometry(QtCore.QRect(900, 3, 60, 25))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.updateCardBtn.setFont(font)
        self.updateCardBtn.setStyleSheet("color:white;border:none;border-radius:5px;background-color:blue ")
        self.updateCardBtn.setObjectName("updateCardBtn")
        self.updateCardBtn.setText('绑卡')
        self.updateCardBtn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        self.card_label = QtWidgets.QLabel(self.status_widget)
        self.card_label.setGeometry(QtCore.QRect(970, 5, 250, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(9)
        self.card_label.setFont(font)
        self.card_label.setStyleSheet("color:#4F4F4F; ")
        self.card_label.setObjectName("card_label")
        self.card_label.setText(self.user.get('cardCode'))

        self.label_4 = QtWidgets.QLabel(self.status_widget)
        self.label_4.setGeometry(QtCore.QRect(1235, 5, 60, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_4.setFont(font)
        self.label_4.setStyleSheet("color:gray;")
        self.label_4.setObjectName("label_4")
        self.account_label = QtWidgets.QLabel(self.status_widget)
        self.account_label.setGeometry(QtCore.QRect(1295, 5, 150, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.account_label.setFont(font)
        self.account_label.setStyleSheet("color:#4F4F4F;")
        self.account_label.setObjectName("account_label")
        self.label_9 = QtWidgets.QLabel(self.status_widget)
        self.label_9.setGeometry(QtCore.QRect(1460, 5, 40, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_9.setFont(font)
        self.label_9.setStyleSheet("color:gray;")
        self.label_9.setObjectName("label_9")
        self.score_label = QtWidgets.QLabel(self.status_widget)
        self.score_label.setGeometry(QtCore.QRect(1505, 5, 60, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.score_label.setFont(font)
        self.score_label.setStyleSheet("color:#4F4F4F;")
        self.score_label.setObjectName("score_label")
        self.label_11 = QtWidgets.QLabel(self.status_widget)
        self.label_11.setGeometry(QtCore.QRect(610, 5, 80, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_11.setFont(font)
        self.label_11.setStyleSheet("color:gray;")
        self.label_11.setObjectName("label_11")
        self.shop_name_label = QtWidgets.QLabel(self.status_widget)
        self.shop_name_label.setGeometry(QtCore.QRect(690, 5, 200, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.shop_name_label.setFont(font)
        self.shop_name_label.setStyleSheet("color:#4F4F4F;")
        self.shop_name_label.setObjectName("shop_name_label")
        self.upload_widget = QtWidgets.QWidget(self.centralwidget)
        self.upload_widget.setGeometry(QtCore.QRect(230, 30, 1621, 961))
        self.upload_widget.setObjectName("upload_widget")

        self.add_data_btn = QtWidgets.QPushButton(self.upload_widget)
        self.add_data_btn.setGeometry(QtCore.QRect(20, 15, 100, 35))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.add_data_btn.setFont(font)
        self.add_data_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.add_data_btn.setStyleSheet("color:#FC8848;\n"
                                        "border:1px solid #FC8848;\n"
                                        "border-radius:7px;")
        taobao = QtGui.QIcon()
        taobao.addPixmap(QtGui.QPixmap("icon/淘宝.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.add_data_btn.setIconSize(QtCore.QSize(25, 25))
        self.add_data_btn.setIcon(taobao)
        self.add_data_btn.setObjectName("add_data_btn")

        self.open_jingdong_btn = QtWidgets.QPushButton(self.upload_widget)
        self.open_jingdong_btn.setGeometry(QtCore.QRect(150, 15, 100, 35))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.open_jingdong_btn.setFont(font)
        self.open_jingdong_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.open_jingdong_btn.setStyleSheet("color:#E12319;\n"
                                             "border:1px solid #E12319;\n"
                                             "border-radius:7px;")
        jingdong = QtGui.QIcon()
        jingdong.addPixmap(QtGui.QPixmap("icon/京东-01.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.open_jingdong_btn.setIconSize(QtCore.QSize(25, 25))
        self.open_jingdong_btn.setIcon(jingdong)
        self.open_jingdong_btn.setObjectName("open_jingdong_btn")
        self.open_jingdong_btn.setText('某东')

        self.open_pdd_btn = QtWidgets.QPushButton(self.upload_widget)
        self.open_pdd_btn.setGeometry(QtCore.QRect(280, 15, 100, 35))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.open_pdd_btn.setFont(font)
        self.open_pdd_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.open_pdd_btn.setStyleSheet("color:#F40009;\n"
                                        "border:1px solid #F40009;\n"
                                        "border-radius:7px;")
        pdd1 = QtGui.QIcon()
        pdd1.addPixmap(QtGui.QPixmap("icon/pdd1.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.open_pdd_btn.setIconSize(QtCore.QSize(25, 25))
        self.open_pdd_btn.setIcon(pdd1)
        self.open_pdd_btn.setObjectName("open_jingdong_btn")
        self.open_pdd_btn.setText('拼夕夕')

        self.links_text = QtWidgets.QTextEdit(self.upload_widget)
        self.links_text.setGeometry(QtCore.QRect(20, 60, 1580, 200))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.links_text.setFont(font)
        self.links_text.setStyleSheet("color:#4F4F4F;\n"
                                      "border:1px solid #e0e0e0;\n"
                                      "border-radius:5px;\n"
                                      "padding:0px 10px;")
        self.links_text.setPlaceholderText("多条地址换行或逗号区分，一次最多1000条")
        self.links_text.setObjectName("links_text")
        self.links_text.setAcceptRichText(False)
        self.read_link_data = QtWidgets.QPushButton(self.upload_widget)
        self.read_link_data.setGeometry(QtCore.QRect(20, 270, 150, 35))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.read_link_data.setFont(font)
        self.read_link_data.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.read_link_data.setStyleSheet("color:blue;\n"
                                          "border:1px solid blue;\n"
                                          "border-radius:5px;")
        pdd1 = QtGui.QIcon()
        pdd1.addPixmap(QtGui.QPixmap("icon/readdata1.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.read_link_data.setIcon(pdd1)
        self.read_link_data.setObjectName("open_jingdong_btn")
        self.read_link_data.setText('读取商品链接')

        self.upload_goods = QtWidgets.QPushButton(self.upload_widget)
        self.upload_goods.setGeometry(QtCore.QRect(200, 270, 150, 35))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.upload_goods.setFont(font)
        self.upload_goods.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.upload_goods.setStyleSheet("color:white;\n"
                                        "border:none;\n"
                                        "background-color:#477BF4;\n"
                                        "border-radius:5px;")
        pdd1 = QtGui.QIcon()
        pdd1.addPixmap(QtGui.QPixmap("icon/上架.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.upload_goods.setIcon(pdd1)
        self.upload_goods.setObjectName("open_jingdong_btn")
        self.upload_goods.setText('上架商品')

        self.template_combox = QtWidgets.QComboBox(self.upload_widget)
        self.template_combox.setGeometry(QtCore.QRect(370, 272, 150, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.template_combox.setFont(font)
        self.template_combox.setStyleSheet("color:#4F4F4F;\n"
                                           "border:1px solid #e0e0e0;\n"
                                           "border-radius:3px;")

        self.loading_label = QtWidgets.QLabel(self.upload_widget)
        self.loading_label.setGeometry(QtCore.QRect(540, 275, 25, 25))
        self.loading_label.setScaledContents(True)
        self.loading_gif = QMovie('icon/loading.gif')
        self.loading_label.setMovie(self.loading_gif)
        self.loading_gif.start()
        self.loading_label.hide()

        self.upload_goods_progress = QtWidgets.QProgressBar(self.upload_widget)
        self.upload_goods_progress.setGeometry(QtCore.QRect(570, 282, 200, 10))
        self.upload_goods_progress.setStyleSheet('''QProgressBar {
                                                                border:1px solid lightgray; 
                                                                border-radius:5px; 
                                                                }
                                                    QProgressBar::chunk { border:none;border-radius:5px;background-color: #477BF4;}''')
        self.upload_goods_progress.setTextVisible(False)
        self.upload_goods_progress.setRange(0, 100)
        self.upload_goods_progress.setValue(0)
        self.upload_goods_progress.hide()

        self.upload_table = QtWidgets.QTableWidget(self.upload_widget)
        self.upload_table.setGeometry(QtCore.QRect(0, 320, 1621, 660))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.upload_table.setFont(font)
        self.upload_table.setStyleSheet("border:1px solid #e0e0e0;\n"
                                        "border-radius:5px;")
        self.upload_table.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.upload_table.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.upload_table.setMidLineWidth(0)
        self.upload_table.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.upload_table.setRowCount(1)
        self.upload_table.setColumnCount(7)
        self.upload_table.setObjectName("upload_table")

        self.readdata_check_all = QtWidgets.QCheckBox()
        self.readdata_check_all.setMaximumWidth(15)
        self.readdata_check_all.setMaximumHeight(15)
        self.readdata_check_all.clicked.connect(self.account_check_all)
        widget = QtWidgets.QWidget()
        hLayout = QtWidgets.QHBoxLayout()
        hLayout.addWidget(self.readdata_check_all)
        hLayout.setContentsMargins(5, 2, 5, 2)
        widget.setLayout(hLayout)
        widget.setStyleSheet('''background-color: #EAEAEA;border:none;border-radius:0px;''')

        self.upload_table.setCellWidget(0, 0, widget)

        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('序号')
        self.upload_table.setItem(0, 1, item)

        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('图片')
        self.upload_table.setItem(0, 2, item)

        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('商品明细')
        self.upload_table.setItem(0, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('发布状态')
        self.upload_table.setItem(0, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('审核状态')
        self.upload_table.setItem(0, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('操作')
        self.upload_table.setItem(0, 6, item)

        self.upload_table.horizontalHeader().setVisible(False)
        self.upload_table.horizontalHeader().setDefaultSectionSize(200)
        self.upload_table.verticalHeader().setVisible(False)
        self.upload_table.verticalHeader().setDefaultSectionSize(200)
        self.upload_table.verticalHeader().setMinimumSectionSize(40)

        self.upload_table.setColumnWidth(0, 80)
        self.upload_table.setColumnWidth(1, 80)
        self.upload_table.setColumnWidth(2, 160)
        self.upload_table.setColumnWidth(3, 700)
        self.upload_table.setColumnWidth(4, 200)
        self.upload_table.setColumnWidth(5, 200)
        self.upload_table.setColumnWidth(6, 200)
        self.upload_table.setRowHeight(0, 40)

        self.publish_shop_widget = QtWidgets.QWidget(self.centralwidget)
        self.publish_shop_widget.setGeometry(QtCore.QRect(230, 30, 1621, 961))
        self.publish_shop_widget.setObjectName("publish_shop_widget")

        self.add_task_btn = QtWidgets.QPushButton(self.publish_shop_widget)
        self.add_task_btn.setGeometry(QtCore.QRect(40, 20, 121, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.add_task_btn.setFont(font)
        self.add_task_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.add_task_btn.setStyleSheet("color:#4F4F4F;\n"
                                        "border:1px solid #e0e0e0;\n"
                                        "border-radius:2px;")
        self.add_task_btn.setIcon(icon)
        self.add_task_btn.setObjectName("add_task_btn")

        self.task_table = QtWidgets.QTableWidget(self.publish_shop_widget)
        self.task_table.setGeometry(QtCore.QRect(0, 60, 1621, 900))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.task_table.setFont(font)
        self.task_table.setStyleSheet("border:1px solid #e0e0e0;\n"
                                      "border-radius:5px;")
        self.task_table.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.task_table.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.task_table.setMidLineWidth(0)
        self.task_table.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.task_table.setRowCount(3)
        self.task_table.setColumnCount(10)
        self.task_table.setObjectName("task_table")
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 8, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.task_table.setItem(0, 9, item)
        self.task_table.horizontalHeader().setVisible(False)
        self.task_table.horizontalHeader().setDefaultSectionSize(165)
        self.task_table.verticalHeader().setVisible(False)
        self.task_table.verticalHeader().setDefaultSectionSize(40)
        self.task_table.verticalHeader().setMinimumSectionSize(40)

        self.upload_template_widget = QtWidgets.QWidget(self.centralwidget)
        self.upload_template_widget.setGeometry(QtCore.QRect(230, 30, 1621, 961))
        self.upload_template_widget.setObjectName("publish_shop_widget")

        self.add_template_btn = QtWidgets.QPushButton(self.upload_template_widget)
        self.add_template_btn.setGeometry(QtCore.QRect(40, 20, 121, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.add_template_btn.setFont(font)
        self.add_template_btn.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.add_template_btn.setStyleSheet("color:#4F4F4F;\n"
                                            "border:1px solid #e0e0e0;\n"
                                            "border-radius:2px;")
        self.add_template_btn.setIcon(icon)
        self.add_template_btn.setObjectName("add_template_btn")
        self.add_template_btn.setText('添加模版')

        self.template_table = QtWidgets.QTableWidget(self.upload_template_widget)
        self.template_table.setGeometry(QtCore.QRect(0, 60, 1621, 900))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.template_table.setFont(font)
        self.template_table.setStyleSheet("border:1px solid #e0e0e0;\n"
                                          "border-radius:5px;")
        self.template_table.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.template_table.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.template_table.setMidLineWidth(0)
        self.template_table.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.template_table.setRowCount(1)
        self.template_table.setColumnCount(4)
        self.template_table.setObjectName("task_table")
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('序号')
        self.template_table.setItem(0, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('模版名称')
        self.template_table.setItem(0, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('时间')
        self.template_table.setItem(0, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('操作')
        self.template_table.setItem(0, 3, item)

        self.template_table.horizontalHeader().setVisible(False)
        self.template_table.horizontalHeader().setDefaultSectionSize(165)
        self.template_table.verticalHeader().setVisible(False)
        self.template_table.verticalHeader().setDefaultSectionSize(40)
        self.template_table.verticalHeader().setMinimumSectionSize(40)
        self.template_table.setColumnWidth(0, 100)
        self.template_table.setColumnWidth(1, 1000)
        self.template_table.setColumnWidth(2, 250)
        self.template_table.setColumnWidth(3, 269)

        self.filter_widget = QtWidgets.QWidget(self.centralwidget)
        self.filter_widget.setGeometry(QtCore.QRect(230, 30, 1621, 961))
        self.filter_widget.setObjectName("filter_widget")
        self.label_5 = QtWidgets.QLabel(self.filter_widget)
        self.label_5.setGeometry(QtCore.QRect(30, 20, 71, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_5.setFont(font)
        self.label_5.setStyleSheet("color:#4F4F4F;")
        self.label_5.setObjectName("label_5")
        self.select_shop = QtWidgets.QComboBox(self.filter_widget)
        self.select_shop.setGeometry(QtCore.QRect(110, 15, 241, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.select_shop.setFont(font)
        self.select_shop.setStyleSheet("color:#4F4F4F;\n"
                                       "border:1px solid #e0e0e0;\n"
                                       "border-radius:2px;")
        self.select_shop.setPlaceholderText("选择店铺")
        self.select_shop.setDuplicatesEnabled(False)
        self.select_shop.setObjectName("select_shop")
        self.select_shop.addItem("")
        self.select_shop.addItem("")
        self.refresh_shop = QtWidgets.QPushButton(self.filter_widget)
        self.refresh_shop.setGeometry(QtCore.QRect(350, 12, 35, 35))
        self.refresh_shop.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.refresh_shop.setStyleSheet("border:none;\n"
                                        "background-color:none;")
        self.refresh_shop.setText("")
        icon3 = QtGui.QIcon()
        icon3.addPixmap(QtGui.QPixmap("icon/refresh_shop1.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.refresh_shop.setIcon(icon3)
        self.refresh_shop.setObjectName("refresh_shop")
        self.label_10 = QtWidgets.QLabel(self.filter_widget)
        self.label_10.setGeometry(QtCore.QRect(380, 20, 111, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_10.setFont(font)
        self.label_10.setStyleSheet("color:#4F4F4F;")
        self.label_10.setObjectName("label_10")
        self.shop_name = QtWidgets.QLabel(self.filter_widget)
        self.shop_name.setGeometry(QtCore.QRect(490, 20, 241, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.shop_name.setFont(font)
        self.shop_name.setStyleSheet("color:#4F4F4F;")
        self.shop_name.setObjectName("shop_name")
        self.label_13 = QtWidgets.QLabel(self.filter_widget)
        self.label_13.setGeometry(QtCore.QRect(30, 70, 71, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_13.setFont(font)
        self.label_13.setStyleSheet("color:#4F4F4F;")
        self.label_13.setObjectName("label_13")
        self.import_file_dir = QtWidgets.QLineEdit(self.filter_widget)
        self.import_file_dir.setGeometry(QtCore.QRect(110, 65, 241, 30))
        self.import_file_dir.setStyleSheet("color:#4F4F4F;\n"
                                           "border:1px solid #e0e0e0;\n"
                                           "border-radius:2px;")
        self.import_file_dir.setObjectName("import_file_dir")
        self.choose_file = QtWidgets.QPushButton(self.filter_widget)
        self.choose_file.setGeometry(QtCore.QRect(360, 65, 100, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.choose_file.setFont(font)
        self.choose_file.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.choose_file.setStyleSheet("color:#4F4F4F;\n"
                                       "border:1px solid #e0e0e0;\n"
                                       "border-radius:2px;")
        self.choose_file.setObjectName("choose_file")
        self.reset_data = QtWidgets.QPushButton(self.filter_widget)
        self.reset_data.setGeometry(QtCore.QRect(470, 65, 100, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.reset_data.setFont(font)
        self.reset_data.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.reset_data.setStyleSheet("color:#4F4F4F;\n"
                                      "border:1px solid #e0e0e0;\n"
                                      "border-radius:2px;")
        self.reset_data.setObjectName("reset_data")
        self.pre_data = QtWidgets.QPushButton(self.filter_widget)
        self.pre_data.setGeometry(QtCore.QRect(580, 65, 80, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.pre_data.setFont(font)
        self.pre_data.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.pre_data.setStyleSheet("color:white;\n"
                                    "border:none;\n"
                                    "border-radius:2px;\n"
                                    "background-color:blue;")
        self.pre_data.setObjectName("pre_data")
        self.next_data = QtWidgets.QPushButton(self.filter_widget)
        self.next_data.setGeometry(QtCore.QRect(670, 65, 80, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.next_data.setFont(font)
        self.next_data.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.next_data.setStyleSheet("color:white;\n"
                                     "border:none;\n"
                                     "border-radius:2px;\n"
                                     "background-color:blue;")
        self.next_data.setObjectName("next_data")
        self.del_data = QtWidgets.QPushButton(self.filter_widget)
        self.del_data.setGeometry(QtCore.QRect(760, 65, 60, 31))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.del_data.setFont(font)
        self.del_data.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.del_data.setStyleSheet("color:white;\n"
                                    "border:none;\n"
                                    "border-radius:2px;\n"
                                    "background-color:red;")
        self.del_data.setObjectName("del_data")
        self.is_del_sys_data = QtWidgets.QCheckBox(self.filter_widget)
        self.is_del_sys_data.setGeometry(QtCore.QRect(830, 70, 201, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.is_del_sys_data.setFont(font)
        self.is_del_sys_data.setStyleSheet("color:#4F4F4F;\n"
                                           "")
        self.is_del_sys_data.setObjectName("is_del_sys_data")
        self.label_14 = QtWidgets.QLabel(self.filter_widget)
        self.label_14.setGeometry(QtCore.QRect(30, 120, 71, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_14.setFont(font)
        self.label_14.setStyleSheet("color:#4F4F4F;")
        self.label_14.setObjectName("label_14")
        self.label_15 = QtWidgets.QLabel(self.filter_widget)
        self.label_15.setGeometry(QtCore.QRect(110, 120, 100, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_15.setFont(font)
        self.label_15.setStyleSheet("color:#4F4F4F;")
        self.label_15.setObjectName("label_15")
        self.checkBox = QtWidgets.QCheckBox(self.filter_widget)
        self.checkBox.setGeometry(QtCore.QRect(220, 120, 78, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.checkBox.setFont(font)
        self.checkBox.setStyleSheet("color:#4F4F4F;")
        self.checkBox.setObjectName("checkBox")
        self.checkBox_2 = QtWidgets.QCheckBox(self.filter_widget)
        self.checkBox_2.setGeometry(QtCore.QRect(310, 120, 100, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.checkBox_2.setFont(font)
        self.checkBox_2.setStyleSheet("color:#4F4F4F;")
        self.checkBox_2.setObjectName("checkBox_2")
        self.checkBox_3 = QtWidgets.QCheckBox(self.filter_widget)
        self.checkBox_3.setGeometry(QtCore.QRect(430, 120, 80, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.checkBox_3.setFont(font)
        self.checkBox_3.setStyleSheet("color:#4F4F4F;")
        self.checkBox_3.setObjectName("checkBox_3")
        self.checkBox_4 = QtWidgets.QCheckBox(self.filter_widget)
        self.checkBox_4.setGeometry(QtCore.QRect(530, 120, 80, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.checkBox_4.setFont(font)
        self.checkBox_4.setStyleSheet("color:#4F4F4F;")
        self.checkBox_4.setObjectName("checkBox_4")
        self.line = QtWidgets.QFrame(self.filter_widget)
        self.line.setGeometry(QtCore.QRect(0, 220, 1791, 20))
        self.line.setFrameShape(QtWidgets.QFrame.HLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setObjectName("line")
        self.label_16 = QtWidgets.QLabel(self.filter_widget)
        self.label_16.setGeometry(QtCore.QRect(30, 250, 50, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_16.setFont(font)
        self.label_16.setStyleSheet("color:#4F4F4F;")
        self.label_16.setObjectName("label_16")
        self.clear_widget = QtWidgets.QWidget(self.centralwidget)
        self.clear_widget.setEnabled(True)
        self.clear_widget.setGeometry(QtCore.QRect(230, 30, 1621, 961))
        palette = QtGui.QPalette()
        brush = QtGui.QBrush(QtGui.QColor(0, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Active, QtGui.QPalette.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(0, 0, 0))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Inactive, QtGui.QPalette.Window, brush)
        brush = QtGui.QBrush(QtGui.QColor(120, 120, 120))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.WindowText, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Button, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Base, brush)
        brush = QtGui.QBrush(QtGui.QColor(255, 255, 255))
        brush.setStyle(QtCore.Qt.SolidPattern)
        palette.setBrush(QtGui.QPalette.Disabled, QtGui.QPalette.Window, brush)
        self.clear_widget.setPalette(palette)
        self.clear_widget.setStyleSheet("background-color:white;")
        self.clear_widget.setObjectName("clear_widget")
        self.goods_table = QtWidgets.QTableWidget(self.clear_widget)
        self.goods_table.setGeometry(QtCore.QRect(0, 470, 1621, 491))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.goods_table.setFont(font)
        self.goods_table.setStyleSheet("border:1px solid #e0e0e0;\n"
                                       "border-radius:5px;")
        self.goods_table.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.goods_table.setRowCount(1)
        self.goods_table.setColumnCount(10)
        self.goods_table.setObjectName("goods_table")
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.goods_table.setItem(0, 0, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        self.goods_table.setItem(0, 1, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        self.goods_table.setItem(0, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        self.goods_table.setItem(0, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        self.goods_table.setItem(0, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        self.goods_table.setItem(0, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        self.goods_table.setItem(0, 6, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        self.goods_table.setItem(0, 7, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        item.setFlags(
            QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        self.goods_table.setItem(0, 8, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        brush = QtGui.QBrush(QtGui.QColor(234, 234, 234))
        brush.setStyle(QtCore.Qt.SolidPattern)
        item.setBackground(brush)
        self.goods_table.setItem(0, 9, item)
        self.goods_table.horizontalHeader().setVisible(False)
        self.goods_table.horizontalHeader().setDefaultSectionSize(165)
        self.goods_table.verticalHeader().setVisible(False)
        self.goods_table.verticalHeader().setDefaultSectionSize(40)
        self.goods_table.verticalHeader().setMinimumSectionSize(40)
        self.select_shop_2 = QtWidgets.QComboBox(self.clear_widget)
        self.select_shop_2.setGeometry(QtCore.QRect(110, 15, 241, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.select_shop_2.setFont(font)
        self.select_shop_2.setStyleSheet("color:#4F4F4F;\n"
                                         "border:1px solid #e0e0e0;\n"
                                         "border-radius:2px;")
        self.select_shop_2.setPlaceholderText("选择店铺")
        self.select_shop_2.setDuplicatesEnabled(False)
        self.select_shop_2.setObjectName("select_shop_2")
        self.refresh_shop_2 = QtWidgets.QPushButton(self.clear_widget)
        self.refresh_shop_2.setGeometry(QtCore.QRect(350, 12, 35, 35))
        self.refresh_shop_2.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.refresh_shop_2.setStyleSheet("border:none;\n"
                                          "background-color:none;")
        self.refresh_shop_2.setText("")
        self.refresh_shop_2.setIcon(icon3)
        self.refresh_shop_2.setObjectName("refresh_shop_2")
        self.shop_name_2 = QtWidgets.QLabel(self.clear_widget)
        self.shop_name_2.setGeometry(QtCore.QRect(490, 20, 241, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.shop_name_2.setFont(font)
        self.shop_name_2.setStyleSheet("color:#4F4F4F;")
        self.shop_name_2.setObjectName("shop_name_2")
        self.label_18 = QtWidgets.QLabel(self.clear_widget)
        self.label_18.setGeometry(QtCore.QRect(380, 20, 111, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_18.setFont(font)
        self.label_18.setStyleSheet("color:#4F4F4F;")
        self.label_18.setObjectName("label_18")
        self.label_19 = QtWidgets.QLabel(self.clear_widget)
        self.label_19.setGeometry(QtCore.QRect(30, 20, 71, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_19.setFont(font)
        self.label_19.setStyleSheet("color:#4F4F4F;")
        self.label_19.setObjectName("label_19")
        self.query_box = QtWidgets.QGroupBox(self.clear_widget)
        self.query_box.setGeometry(QtCore.QRect(9, 90, 1611, 161))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.query_box.setFont(font)
        self.query_box.setStyleSheet("color:#4F4F4F;")
        self.query_box.setObjectName("query_box")
        self.select_goods = QtWidgets.QComboBox(self.query_box)
        self.select_goods.setGeometry(QtCore.QRect(20, 40, 200, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.select_goods.setFont(font)
        self.select_goods.setStyleSheet("color:#4F4F4F;\n"
                                        "border:1px solid #e0e0e0;\n"
                                        "border-radius:2px;")
        self.select_goods.setCurrentText("")
        self.select_goods.setPlaceholderText("出售中的宝贝")
        self.select_goods.setDuplicatesEnabled(False)
        self.select_goods.setObjectName("select_goods")
        self.select_goods.addItem("")
        self.select_goods.addItem("")
        self.select_time = QtWidgets.QComboBox(self.query_box)
        self.select_time.setGeometry(QtCore.QRect(20, 100, 200, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.select_time.setFont(font)
        self.select_time.setStyleSheet("color:#4F4F4F;\n"
                                       "border:1px solid #e0e0e0;\n"
                                       "border-radius:2px;")
        self.select_time.setCurrentText("")
        self.select_time.setPlaceholderText("最近30天")
        self.select_time.setDuplicatesEnabled(False)
        self.select_time.setObjectName("select_time")
        self.select_time.addItem("")
        self.select_time.addItem("")
        self.min_price = QtWidgets.QLineEdit(self.query_box)
        self.min_price.setGeometry(QtCore.QRect(330, 40, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.min_price.setFont(font)
        self.min_price.setStyleSheet("color:#4F4F4F;\n"
                                     "border:1px solid #e0e0e0;\n"
                                     "border-radius:2px;padding:0px 10px;")
        self.min_price.setObjectName("min_price")
        self.line_2 = QtWidgets.QFrame(self.query_box)
        self.line_2.setGeometry(QtCore.QRect(465, 40, 10, 30))
        self.line_2.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_2.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_2.setObjectName("line_2")
        self.max_price = QtWidgets.QLineEdit(self.query_box)
        self.max_price.setGeometry(QtCore.QRect(480, 40, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.max_price.setFont(font)
        self.max_price.setStyleSheet("color:#4F4F4F;\n"
                                     "border:1px solid #e0e0e0;\n"
                                     "border-radius:2px;\n"
                                     "padding:0px 10px;")
        self.max_price.setObjectName("max_price")
        self.label_21 = QtWidgets.QLabel(self.query_box)
        self.label_21.setGeometry(QtCore.QRect(250, 105, 71, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_21.setFont(font)
        self.label_21.setStyleSheet("color:#4F4F4F;")
        self.label_21.setObjectName("label_21")
        self.max_sales = QtWidgets.QLineEdit(self.query_box)
        self.max_sales.setGeometry(QtCore.QRect(480, 100, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.max_sales.setFont(font)
        self.max_sales.setStyleSheet("color:#4F4F4F;\n"
                                     "border:1px solid #e0e0e0;\n"
                                     "border-radius:2px;\n"
                                     "padding:0px 10px;")
        self.max_sales.setObjectName("max_sales")
        self.line_3 = QtWidgets.QFrame(self.query_box)
        self.line_3.setGeometry(QtCore.QRect(465, 100, 10, 30))
        self.line_3.setFrameShape(QtWidgets.QFrame.HLine)
        self.line_3.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line_3.setObjectName("line_3")
        self.min_sales = QtWidgets.QLineEdit(self.query_box)
        self.min_sales.setGeometry(QtCore.QRect(330, 100, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.min_sales.setFont(font)
        self.min_sales.setStyleSheet("color:#4F4F4F;\n"
                                     "border:1px solid #e0e0e0;\n"
                                     "border-radius:2px;padding:0px 10px;")
        self.min_sales.setObjectName("min_sales")
        self.goods_id = QtWidgets.QTextEdit(self.query_box)
        self.goods_id.setGeometry(QtCore.QRect(720, 30, 661, 98))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.goods_id.setFont(font)
        self.goods_id.setStyleSheet("color:#4F4F4F;\n"
                                    "border:1px solid #e0e0e0;\n"
                                    "border-radius:2px;\n"
                                    "padding:0px 10px;")
        self.goods_id.setPlaceholderText("商品ID/名称")
        self.goods_id.setObjectName("goods_id")
        self.get_goods_btn = QtWidgets.QPushButton(self.query_box)
        self.get_goods_btn.setGeometry(QtCore.QRect(1460, 65, 90, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.get_goods_btn.setFont(font)
        self.get_goods_btn.setStyleSheet("border:none;\n"
                                         "background-color:blue;\n"
                                         "color:white;\n"
                                         "border-radius:3px;")
        self.get_goods_btn.setObjectName("get_goods_btn")
        self.label_20 = QtWidgets.QLabel(self.clear_widget)
        self.label_20.setGeometry(QtCore.QRect(260, 135, 71, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_20.setFont(font)
        self.label_20.setStyleSheet("color:#4F4F4F;")
        self.label_20.setObjectName("label_20")
        self.clear_box = QtWidgets.QGroupBox(self.clear_widget)
        self.clear_box.setGeometry(QtCore.QRect(10, 270, 1611, 191))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.clear_box.setFont(font)
        self.clear_box.setStyleSheet("color:#4F4F4F;")
        self.clear_box.setObjectName("clear_box")
        self.order_ct_min = QtWidgets.QLineEdit(self.clear_box)
        self.order_ct_min.setGeometry(QtCore.QRect(150, 35, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.order_ct_min.setFont(font)
        self.order_ct_min.setStyleSheet("color:#4F4F4F;\n"
                                        "border:1px solid #e0e0e0;\n"
                                        "border-radius:2px;padding:0px 10px;")
        self.order_ct_min.setObjectName("order_ct_min")
        self.exposure_ct_min = QtWidgets.QLineEdit(self.clear_box)
        self.exposure_ct_min.setGeometry(QtCore.QRect(410, 35, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.exposure_ct_min.setFont(font)
        self.exposure_ct_min.setStyleSheet("color:#4F4F4F;\n"
                                           "border:1px solid #e0e0e0;\n"
                                           "border-radius:2px;\n"
                                           "padding:0px 10px;")
        self.exposure_ct_min.setObjectName("exposure_ct_min")
        self.label_22 = QtWidgets.QLabel(self.clear_box)
        self.label_22.setGeometry(QtCore.QRect(280, 90, 110, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_22.setFont(font)
        self.label_22.setStyleSheet("color:#4F4F4F;")
        self.label_22.setObjectName("label_22")
        self.click_person_min = QtWidgets.QLineEdit(self.clear_box)
        self.click_person_min.setGeometry(QtCore.QRect(390, 85, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.click_person_min.setFont(font)
        self.click_person_min.setStyleSheet("color:#4F4F4F;\n"
                                            "border:1px solid #e0e0e0;\n"
                                            "border-radius:2px;padding:0px 10px;")
        self.click_person_min.setObjectName("click_person_min")
        self.exposure_persion_min = QtWidgets.QLineEdit(self.clear_box)
        self.exposure_persion_min.setGeometry(QtCore.QRect(130, 85, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.exposure_persion_min.setFont(font)
        self.exposure_persion_min.setStyleSheet("color:#4F4F4F;\n"
                                                "border:1px solid #e0e0e0;\n"
                                                "border-radius:2px;padding:0px 10px;")
        self.exposure_persion_min.setObjectName("exposure_persion_min")
        self.label_26 = QtWidgets.QLabel(self.clear_box)
        self.label_26.setGeometry(QtCore.QRect(20, 140, 91, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_26.setFont(font)
        self.label_26.setStyleSheet("color:#4F4F4F;")
        self.label_26.setObjectName("label_26")
        self.like_percent_min = QtWidgets.QLineEdit(self.clear_box)
        self.like_percent_min.setGeometry(QtCore.QRect(120, 135, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.like_percent_min.setFont(font)
        self.like_percent_min.setStyleSheet("color:#4F4F4F;\n"
                                            "border:1px solid #e0e0e0;\n"
                                            "border-radius:2px;padding:0px 10px;")
        self.like_percent_min.setObjectName("like_percent_min")
        self.label_27 = QtWidgets.QLabel(self.clear_box)
        self.label_27.setGeometry(QtCore.QRect(270, 140, 100, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_27.setFont(font)
        self.label_27.setStyleSheet("color:#4F4F4F;")
        self.label_27.setObjectName("label_27")
        self.handle_goods_min = QtWidgets.QLineEdit(self.clear_box)
        self.handle_goods_min.setGeometry(QtCore.QRect(380, 135, 130, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.handle_goods_min.setFont(font)
        self.handle_goods_min.setStyleSheet("color:#4F4F4F;\n"
                                            "border:1px solid #e0e0e0;\n"
                                            "border-radius:2px;padding:0px 10px;")
        self.handle_goods_min.setObjectName("handle_goods_min")
        self.ban_goods = QtWidgets.QPushButton(self.clear_box)
        self.ban_goods.setGeometry(QtCore.QRect(1340, 80, 100, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.ban_goods.setFont(font)
        self.ban_goods.setStyleSheet("border:1px solid #e0e0e0;\n"
                                     "border-radius:3px;\n"
                                     "color:#4F4F4F;\n"
                                     "")
        self.ban_goods.setObjectName("ban_goods")
        self.del_goods = QtWidgets.QPushButton(self.clear_box)
        self.del_goods.setGeometry(QtCore.QRect(1460, 80, 100, 30))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.del_goods.setFont(font)
        self.del_goods.setStyleSheet("border:1px solid #e0e0e0;\n"
                                     "border-radius:3px;\n"
                                     "color:#4F4F4F;\n"
                                     "")
        self.del_goods.setObjectName("del_goods")
        self.label_23 = QtWidgets.QLabel(self.clear_widget)
        self.label_23.setGeometry(QtCore.QRect(30, 310, 130, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_23.setFont(font)
        self.label_23.setStyleSheet("color:#4F4F4F;")
        self.label_23.setObjectName("label_23")
        self.label_24 = QtWidgets.QLabel(self.clear_widget)
        self.label_24.setGeometry(QtCore.QRect(310, 310, 110, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_24.setFont(font)
        self.label_24.setStyleSheet("color:#4F4F4F;")
        self.label_24.setObjectName("label_24")
        self.label_25 = QtWidgets.QLabel(self.clear_widget)
        self.label_25.setGeometry(QtCore.QRect(30, 360, 110, 20))
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        self.label_25.setFont(font)
        self.label_25.setStyleSheet("color:#4F4F4F;")
        self.label_25.setObjectName("label_25")
        self.menu_widget.raise_()
        self.filter_widget.raise_()
        self.status_widget.raise_()
        self.upload_widget.raise_()
        self.publish_shop_widget.raise_()
        self.clear_widget.raise_()
        self.account_widget.raise_()
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1856, 32))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.select_goods.setCurrentIndex(-1)
        self.select_time.setCurrentIndex(-1)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        # 事件
        self.addEvent()

        self.initData()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "抖店管家"))
        self.label.setText(_translate("MainWindow", "账号管理"))
        self.menu_account_btn.setText(_translate("MainWindow", "抖店账号"))
        self.label_2.setText(_translate("MainWindow", "发布商品"))
        self.menu_upload_btn.setText(_translate("MainWindow", "上传数据包"))
        self.label_3.setText(_translate("MainWindow", "软件设置"))
        self.menu_pubulish_shop_btn.setText(_translate("MainWindow", "发布抖店"))
        self.menu_filter_btn.setText(_translate("MainWindow", "以图筛货"))
        self.menu_clear_btn.setText(_translate("MainWindow", "清理无流量"))
        self.add_account_btn.setText(_translate("MainWindow", "添加账号"))
        __sortingEnabled = self.account_table.isSortingEnabled()
        self.account_table.setSortingEnabled(False)

        self.check_all_account = QtWidgets.QCheckBox()
        self.check_all_account.setMaximumWidth(15)
        self.check_all_account.setMaximumHeight(15)
        self.check_all_account.clicked.connect(self.account_check_all)
        widget = QtWidgets.QWidget()
        hLayout = QtWidgets.QHBoxLayout()
        hLayout.addWidget(self.check_all_account)
        hLayout.setContentsMargins(5, 2, 5, 2)
        widget.setLayout(hLayout)
        widget.setStyleSheet('''background-color: #EAEAEA;border:none;border-radius:0px;''')

        self.account_table.setCellWidget(0, 0, widget)
        item = self.account_table.item(0, 1)
        item.setText(_translate("MainWindow", "序号"))
        item = self.account_table.item(0, 2)
        item.setText(_translate("MainWindow", "店铺名"))
        item = self.account_table.item(0, 3)
        item.setText(_translate("MainWindow", "账号"))
        item = self.account_table.item(0, 4)
        item.setText(_translate("MainWindow", "到期时间"))
        item = self.account_table.item(0, 5)
        item.setText(_translate("MainWindow", "数量包"))
        item = self.account_table.item(0, 6)
        item.setText(_translate("MainWindow", "多多包"))
        item = self.account_table.item(0, 7)
        item.setText(_translate("MainWindow", "登录时间"))
        item = self.account_table.item(0, 8)
        item.setText(_translate("MainWindow", "操作"))
        self.account_table.setSortingEnabled(__sortingEnabled)
        self.del_account_btn.setText(_translate("MainWindow", "批量删除"))
        self.refresh_shop_btn.setText(_translate("MainWindow", "刷新店铺"))
        self.label_4.setText(_translate("MainWindow", "用户名:"))
        self.account_label.setText(_translate("MainWindow", "17688538499"))
        self.label_9.setText(_translate("MainWindow", "点数:"))
        self.score_label.setText(_translate("MainWindow", "52365"))
        self.label_11.setText(_translate("MainWindow", "当前店铺:"))
        self.shop_name_label.setText(_translate("MainWindow", "--"))
        self.add_data_btn.setText(_translate("MainWindow", "某宝"))
        __sortingEnabled = self.upload_table.isSortingEnabled()
        self.upload_table.setSortingEnabled(False)

        self.upload_table.setSortingEnabled(__sortingEnabled)
        self.add_task_btn.setText(_translate("MainWindow", "添加任务"))
        __sortingEnabled = self.task_table.isSortingEnabled()
        self.task_table.setSortingEnabled(False)
        item = self.task_table.item(0, 0)
        item.setText(_translate("MainWindow", "序号"))
        item = self.task_table.item(0, 1)
        item.setText(_translate("MainWindow", "店铺名"))
        item = self.task_table.item(0, 2)
        item.setText(_translate("MainWindow", "进度"))
        item = self.task_table.item(0, 3)
        item.setText(_translate("MainWindow", "状态"))
        item = self.task_table.item(0, 4)
        item.setText(_translate("MainWindow", "成功数量"))
        item = self.task_table.item(0, 5)
        item.setText(_translate("MainWindow", "失败数量"))
        item = self.task_table.item(0, 6)
        item.setText(_translate("MainWindow", "过滤数量"))
        item = self.task_table.item(0, 7)
        item.setText(_translate("MainWindow", "数据包"))
        item = self.task_table.item(0, 8)
        item.setText(_translate("MainWindow", "创建时间"))
        item = self.task_table.item(0, 9)
        item.setText(_translate("MainWindow", "操作"))
        self.task_table.setSortingEnabled(__sortingEnabled)
        self.label_5.setText(_translate("MainWindow", "店铺选择:"))
        self.select_shop.setItemText(0, _translate("MainWindow", "日用品专卖店"))
        self.select_shop.setItemText(1, _translate("MainWindow", "鞋袜专卖店"))
        self.label_10.setText(_translate("MainWindow", "当前选择店铺:"))
        self.shop_name.setText(_translate("MainWindow", "--"))
        self.label_13.setText(_translate("MainWindow", "导入数据:"))
        self.choose_file.setText(_translate("MainWindow", "选择文件"))
        self.reset_data.setText(_translate("MainWindow", "重置数据"))
        self.pre_data.setText(_translate("MainWindow", "上一条"))
        self.next_data.setText(_translate("MainWindow", "上一条"))
        self.del_data.setText(_translate("MainWindow", "删除"))
        self.is_del_sys_data.setText(_translate("MainWindow", "删除时是否清空回收站"))
        self.label_14.setText(_translate("MainWindow", "当前显示:"))
        self.label_15.setText(_translate("MainWindow", "0 / 0"))
        self.checkBox.setText(_translate("MainWindow", "主图"))
        self.checkBox_2.setText(_translate("MainWindow", "3 : 4主图"))
        self.checkBox_3.setText(_translate("MainWindow", "详情图"))
        self.checkBox_4.setText(_translate("MainWindow", "SKU图"))
        self.label_16.setText(_translate("MainWindow", "主图:"))
        __sortingEnabled = self.goods_table.isSortingEnabled()
        self.goods_table.setSortingEnabled(False)
        item = self.goods_table.item(0, 0)
        item.setText(_translate("MainWindow", "商品标题"))
        item = self.goods_table.item(0, 1)
        item.setText(_translate("MainWindow", "销量"))
        item = self.goods_table.item(0, 2)
        item.setText(_translate("MainWindow", "售价"))
        item = self.goods_table.item(0, 3)
        item.setText(_translate("MainWindow", "创建时间"))
        item = self.goods_table.item(0, 4)
        item.setText(_translate("MainWindow", "成交订单数"))
        item = self.goods_table.item(0, 5)
        item.setText(_translate("MainWindow", "曝光次数"))
        item = self.goods_table.item(0, 6)
        item.setText(_translate("MainWindow", "曝光人数"))
        item = self.goods_table.item(0, 7)
        item.setText(_translate("MainWindow", "点击人数"))
        item = self.goods_table.item(0, 8)
        item.setText(_translate("MainWindow", "好评率(%)"))
        item = self.goods_table.item(0, 9)
        item.setText(_translate("MainWindow", "状态"))
        self.goods_table.setSortingEnabled(__sortingEnabled)
        self.shop_name_2.setText(_translate("MainWindow", "--"))
        self.label_18.setText(_translate("MainWindow", "当前选择店铺:"))
        self.label_19.setText(_translate("MainWindow", "店铺选择:"))
        self.query_box.setTitle(_translate("MainWindow", "查询设置"))
        self.select_goods.setItemText(0, _translate("MainWindow", "日用品专卖店"))
        self.select_goods.setItemText(1, _translate("MainWindow", "鞋袜专卖店"))
        self.select_time.setItemText(0, _translate("MainWindow", "日用品专卖店"))
        self.select_time.setItemText(1, _translate("MainWindow", "鞋袜专卖店"))
        self.min_price.setText(_translate("MainWindow", "0"))
        self.max_price.setText(_translate("MainWindow", "999"))
        self.label_21.setText(_translate("MainWindow", "销量区间:"))
        self.max_sales.setText(_translate("MainWindow", "999"))
        self.min_sales.setText(_translate("MainWindow", "0"))
        self.get_goods_btn.setText(_translate("MainWindow", "获取商品"))
        self.label_20.setText(_translate("MainWindow", "价格区间:"))
        self.clear_box.setTitle(_translate("MainWindow", "清理选项"))
        self.order_ct_min.setText(_translate("MainWindow", "0"))
        self.exposure_ct_min.setText(_translate("MainWindow", "0"))
        self.label_22.setText(_translate("MainWindow", "点击人数-小于"))
        self.click_person_min.setText(_translate("MainWindow", "0"))
        self.exposure_persion_min.setText(_translate("MainWindow", "0"))
        self.label_26.setText(_translate("MainWindow", "好评率-小于"))
        self.like_percent_min.setText(_translate("MainWindow", "0"))
        self.label_27.setText(_translate("MainWindow", "处理商品数量"))
        self.handle_goods_min.setText(_translate("MainWindow", "0"))
        self.ban_goods.setText(_translate("MainWindow", "下架商品"))
        self.del_goods.setText(_translate("MainWindow", "删除商品"))
        self.label_23.setText(_translate("MainWindow", "成交订单数-小于"))
        self.label_24.setText(_translate("MainWindow", "曝光次数-小于"))
        self.label_25.setText(_translate("MainWindow", "曝光人数-小于"))

    def addEvent(self):
        self.menu_account_btn.clicked.connect(self.showAccountPanel)
        self.menu_upload_btn.clicked.connect(self.showupload_widget)
        self.menu_pubulish_shop_btn.clicked.connect(self.showpublish_shop_widget)
        self.menu_template_btn.clicked.connect(self.show_template_widget)
        self.menu_filter_btn.clicked.connect(self.showfilter_widget)
        self.menu_clear_btn.clicked.connect(self.showclear_widget)

        self.add_account_btn.clicked.connect(self.add_account)
        self.del_account_btn.clicked.connect(self.del_all_account)
        self.refresh_shop_btn.clicked.connect(self.refresh_shop_fun)

        self.add_data_btn.clicked.connect(self.open_taobao)
        self.read_link_data.clicked.connect(self.read_links)
        self.readdata_check_all.clicked.connect(self.check_all_goods)

        self.upload_goods.clicked.connect(self.upload_goods_fun)

        self.refresh_shop_2.clicked.connect(self.change_clean_shop)

        self.ban_goods.clicked.connect(self.ban_goods_fun)
        self.del_goods.clicked.connect(self.del_goods_fun2)
        self.add_template_btn.clicked.connect(self.openAddTemplateWindow)
        self.updateCardBtn.clicked.connect(self.showCardPage)

    def initData(self):
        self.account_label.setText(self.user['username'])
        self.score_label.setText(str(self.user['score']))
        accounts = data.get_val('accounts')
        current_shop = str(data.get_val('current.shop')).strip()
        if accounts:
            js = json.loads(accounts)
        else:
            js = []
        for item in js:
            is_current_shop = str(item['account']) == current_shop
            self.addtableRow(item['shop_name'], item['account'], item['login_dt'], is_current_shop)
            if current_shop and is_current_shop:
                self.shop_name_label.setText(item['shop_name'])

    def showCardPage(self):
        self.cardWindow = QMainWindow()
        self.ui = kmjm.Ui_MainWindow()
        self.ui.setupUi(self.cardWindow, self.user, self)
        self.center(self.cardWindow)
        self.cardWindow.setWindowIcon(QIcon("icon/logo.ico"))
        self.cardWindow.show()

    def refreshUser(self):
        succ, data = httpBiz.refreshUser(self.user['username'])
        if succ:
            self.user = data
            self.card_label.setText(self.user.get('cardCode'))
            self.score_label.setText(str(self.user.get('score')))

    def updateCurrentTemplate(self):
        data.set_val('current.template', str(self.template_combox.currentText()))
        data.save_cfg()

    def openAddTemplateWindow(self, template_data=None):
        self.templateWindow = QMainWindow()
        self.ui = xjjm.Ui_MainWindow()
        self.ui.setupUi(self.templateWindow, self, template_data)
        self.center(self.templateWindow)
        self.templateWindow.setWindowIcon(QIcon("icon/logo.ico"))
        self.templateWindow.show()

    def checkNum(self, num):
        try:
            int(num)
            return True
        except:
            return False

    def ban_goods_fun(self):
        order_ct_min_str = self.order_ct_min.text().strip()
        exposure_ct_min_str = self.exposure_ct_min.text().strip()
        exposure_persion_min_str = self.exposure_persion_min.text().strip()
        click_person_min_str = self.click_person_min.text().strip()
        like_percent_min_str = self.like_percent_min.text().strip()
        handle_goods_min_str = self.handle_goods_min.text().strip()
        if not self.checkNum(order_ct_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【成交订单数】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(exposure_ct_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【曝光次数】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(exposure_persion_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【曝光人数】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(click_person_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【点击人数】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(like_percent_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【好评率】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(handle_goods_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【处理商品数量】不是数字，请重新填写！').exec_()
            return
        info = {
            'order_ct_min_str': order_ct_min_str,
            'exposure_ct_min_str': exposure_ct_min_str,
            'exposure_persion_min_str': exposure_persion_min_str,
            'click_person_min_str': click_person_min_str,
            'like_percent_min_str': like_percent_min_str,
            'handle_goods_min_str': handle_goods_min_str,
        }
        # 3.创建一个子线程
        self.thread = BanGoodsThreads(info)
        # 6.连接槽函数
        self.thread.pic_thread.connect(self.update_clear_table)
        self.thread.start()  # 使用子线程执行run里面的代码

    def del_goods_fun2(self):
        order_ct_min_str = self.order_ct_min.text().strip()
        exposure_ct_min_str = self.exposure_ct_min.text().strip()
        exposure_persion_min_str = self.exposure_persion_min.text().strip()
        click_person_min_str = self.click_person_min.text().strip()
        like_percent_min_str = self.like_percent_min.text().strip()
        handle_goods_min_str = self.handle_goods_min.text().strip()
        if not self.checkNum(order_ct_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【成交订单数】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(exposure_ct_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【曝光次数】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(exposure_persion_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【曝光人数】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(click_person_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【点击人数】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(like_percent_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【好评率】不是数字，请重新填写！').exec_()
            return
        if not self.checkNum(handle_goods_min_str):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '【处理商品数量】不是数字，请重新填写！').exec_()
            return
        info = {
            'order_ct_min_str': order_ct_min_str,
            'exposure_ct_min_str': exposure_ct_min_str,
            'exposure_persion_min_str': exposure_persion_min_str,
            'click_person_min_str': click_person_min_str,
            'like_percent_min_str': like_percent_min_str,
            'handle_goods_min_str': handle_goods_min_str,
        }
        # 3.创建一个子线程
        self.thread = DelGoodsThreads(info)
        # 6.连接槽函数
        self.thread.pic_thread.connect(self.update_clear_table)
        self.thread.start()  # 使用子线程执行run里面的代码

    def update_clear_table(self, data_list, status):
        last_ct = self.goods_table.rowCount()
        self.goods_table.setRowCount(last_ct + len(data_list))
        for i in range(last_ct, last_ct + len(data_list)):
            data = data_list[i - last_ct]
            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['title'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 0, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['sales'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 1, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['price'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 2, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['createTm'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 3, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['order_ct'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 4, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['exposure_ct'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 5, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['exposure_person'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 6, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['click_person'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 7, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(data['like_percent'])
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 8, item)

            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setText(status)
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            self.goods_table.setItem(i, 9, item)

    def check_all_goods(self):
        flag = self.readdata_check_all.isChecked()
        for i in range(self.upload_table.rowCount()):
            if i > 0:
                checkbox = self.upload_table.cellWidget(i, 0).checkbox
                if flag:
                    checkbox.setCheckState(2)
                else:
                    checkbox.setCheckState(0)

    def getLinkIdAndType(self, link):
        # url_type = ''
        if link.startswith('https://detail.1688.com'):
            result = parse.urlparse(link)
            id = result.path.replace('/offer/', '').replace('.html', '')
            url_type = '1688'
        else:
            if link.startswith('https://item.taobao.com/item.htm'):
                url = link.replace('https://item.taobao.com/item.htm',
                                   'https://h5.m.taobao.com/awp/core/detail.htm')
            else:
                url = link.replace('https://detail.tmall.com/item.htm', 'https://detail.m.tmall.com/item.htm')
            result = parse.urlparse(url)
            query_dict = parse.parse_qs(result.query)
            ids = query_dict.get('id', [])
            id = ids[0]
            url_type = 'taobao'
        return id, url_type

    def read_links(self):
        try:
            score = int(self.score_label.text())
        except:
            score = 0
        if score <= 0:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '点数已不足，请先充值再使用！').exec_()
            return
        current_goods_ids = []
        for i in range(self.upload_table.rowCount()):
            if i > 0:
                goodsid = self.upload_table.cellWidget(i, 3).goodsid.text()
                current_goods_ids.append(goodsid)
        links = self.links_text.toPlainText()
        links = links.replace('，', ',').replace('\n', ',')
        link_arr = links.split(',')
        id_arr = []
        for link in link_arr:
            if not link:
                continue
            id, url_type = self.getLinkIdAndType(link)
            if id in current_goods_ids:
                continue
            info = {
                'id': id,
                'url_type': url_type,
            }
            id_arr.append(info)
        limit_count = 10
        if len(id_arr) > limit_count:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', f'当前已超过限制【{limit_count}条】！').exec_()
            return
        # 3.创建一个子线程
        self.thread = MyThreads(id_arr, self.user)
        # 6.连接槽函数
        self.thread.processbar_start_th.connect(self.read_links_async_start)
        self.thread.pic_thread.connect(self.read_links_async)
        self.thread.processbar_end_th.connect(self.read_links_async_end)
        self.thread.start()  # 使用子线程执行run里面的代码

    def read_links_async_start(self):
        self.read_link_data.setDisabled(True)
        self.read_link_data.setStyleSheet("color:#b9b9ff;\n"
                                          "border:1px solid #b9b9ff;\n"
                                          "border-radius:5px;")
        self.upload_goods_progress.show()
        self.loading_label.show()
        self.upload_goods_progress.setValue(0)

    def read_links_async_end(self, goods_list):
        self.read_link_data.setDisabled(False)
        self.read_link_data.setStyleSheet("color:blue;\n"
                                          "border:1px solid blue;\n"
                                          "border-radius:5px;")
        self.goods_list = goods_list
        self.upload_goods_progress.hide()
        self.loading_label.hide()

    def read_links_async(self, data_list, pec, score):
        self.upload_goods_progress.show()
        self.loading_label.show()
        self.upload_goods_progress.setValue(pec)
        if score > 0:
            self.score_label.setText(str(score))
        for data in data_list:
            if data and data['title']:
                self.addGoodstableRow(data['mainimages'][0], data['title'], data['id'], str(data['price']),
                                      str(data['cat_name']), data_list)

    def addGoodstableRow(self, img_url, title_in, goodid_in, price_in, cat_name, data_list):
        self.upload_table.setRowCount(self.upload_table.rowCount() + 1)
        idx = self.upload_table.rowCount()
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)

        widget = QtWidgets.QWidget()
        widget.checkbox = QtWidgets.QCheckBox()
        widget.checkbox.setMaximumWidth(15)
        widget.checkbox.setMaximumHeight(15)

        hLayout = QtWidgets.QHBoxLayout()
        hLayout.addWidget(widget.checkbox)
        hLayout.setContentsMargins(5, 2, 5, 2)
        widget.setLayout(hLayout)
        widget.setStyleSheet('''border:none;border-radius:0px;''')
        self.upload_table.setCellWidget(idx - 1, 0, widget)

        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText(str(idx - 1))
        self.upload_table.setItem(idx - 1, 1, item)

        widget1 = QtWidgets.QWidget()
        widget1.qlablel1 = QtWidgets.QLabel()
        if not str(img_url).startswith('http'):
            img_url = 'https:' + img_url
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
            'If-None-Natch': '',
            'If-Modified-Since': ''
        }
        code_pic = requests.get(img_url, headers=headers).content
        photo = QtGui.QPixmap()
        # photo.setTransformationMode(QtCore.Qt.SmoothTransformation)
        photo.loadFromData(code_pic)
        widget1.qlablel1.setPixmap(photo)
        widget1.qlablel1.setScaledContents(True)
        # widget.checkbox.setMaximumWidth(15)
        # widget.checkbox.setMaximumHeight(15)
        widget1.qlablel2 = QtWidgets.QLabel()
        widget1.qlablel2.setText("淘宝")
        widget1.qlablel2.setAlignment(QtCore.Qt.AlignCenter)
        widget1.qlablel2.setFont(font)

        vLayout = QtWidgets.QVBoxLayout()
        vLayout.addWidget(widget1.qlablel1)
        vLayout.addWidget(widget1.qlablel2)
        vLayout.setContentsMargins(20, 10, 20, 10)
        widget1.setLayout(vLayout)
        widget1.setStyleSheet('''border:none;border-radius:0px;''')
        self.upload_table.setCellWidget(idx - 1, 2, widget1)

        # item = QtWidgets.QTableWidgetItem()
        # item.setTextAlignment(QtCore.Qt.AlignCenter)
        # item.setFlags(
        #     QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        # item.setText(account)
        # self.upload_table.setItem(idx - 1, 3, item)

        vLayout = QtWidgets.QVBoxLayout()
        widget2 = QtWidgets.QWidget()
        widget2.title_label = QtWidgets.QLabel()
        widget2.title_label.setText('标题：')
        widget2.title_label.setFont(font)
        widget2.title_label.setMaximumSize(70, 30)

        widget2.title = QtWidgets.QLineEdit()
        widget2.title.setText(title_in)
        widget2.title.setFont(font)
        widget2.title.setStyleSheet('border:1px solid lightgray;border-radius:5px;')
        widget2.title.setMaximumSize(700, 30)

        hLayout1 = QtWidgets.QHBoxLayout()
        hLayout1.addWidget(widget2.title_label)
        hLayout1.addWidget(widget2.title)
        hLayout1.setAlignment(QtCore.Qt.AlignLeft)
        vLayout.addLayout(hLayout1)

        widget2.goodsid_label = QtWidgets.QLabel()
        widget2.goodsid_label.setText('商品id：')
        widget2.goodsid_label.setMaximumSize(80, 30)

        widget2.goodsid_label.setFont(font)
        widget2.goodsid = QtWidgets.QLabel()
        widget2.goodsid.setText(str(goodid_in))
        widget2.goodsid.setFont(font)
        widget2.goodsid.setFixedSize(150, 30)

        widget2.price_label = QtWidgets.QLabel()
        widget2.price_label.setText('售价：')
        widget2.price_label.setFont(font)

        widget2.price = QtWidgets.QLabel()
        widget2.price.setText('￥' + price_in)
        widget2.price.setFont(font)
        widget2.price.setMaximumSize(200, 30)

        widget2.price_source = QtWidgets.QLabel()
        widget2.price_source.setText('(来源：￥' + price_in + ')')
        widget2.price_source.setFont(font)
        widget2.price_source.setStyleSheet('color:gray;')
        widget2.price_source.setMaximumSize(200, 30)

        hLayout2 = QtWidgets.QHBoxLayout()
        hLayout2.addWidget(widget2.goodsid_label)
        hLayout2.addWidget(widget2.goodsid)
        hLayout2.addWidget(widget2.price_label)
        hLayout2.addWidget(widget2.price)
        hLayout2.addWidget(widget2.price_source)

        hLayout2.setAlignment(QtCore.Qt.AlignLeft)
        vLayout.addLayout(hLayout2)

        widget2.type_btn = QtWidgets.QPushButton()
        widget2.type_btn.setText('分类设置')
        widget2.type_btn.setFont(font)
        widget2.type_btn.setStyleSheet(
            'border:none;background-color:#18C2D7;color:white;border-radius:5px;text-align:center;')
        widget2.type_btn.setFixedSize(90, 40)

        widget2.type_lable = QtWidgets.QLabel()
        widget2.type_lable.setText('类目：')
        widget2.type_lable.setFont(font)
        widget2.type_lable.setMaximumSize(70, 30)

        # widget2.type_input = QtWidgets.QLabel()
        widget2.type_input = QtWidgets.QLineEdit()
        widget2.type_input.setFont(font)
        if not cat_name:
            widget2.type_input.setText('*没有开通此类目')
            widget2.type_input.setStyleSheet('color:red; border:1px solid lightgray; border-radius:5px;')
        else:
            widget2.type_input.setText(cat_name)
            widget2.type_input.setStyleSheet('color:#4f4f4f; border:1px solid lightgray; border-radius:5px;')

        widget2.type_input.returnPressed.connect(
            lambda: self.edit_goods_type(widget2.goodsid.text(), widget2.type_input.text()))
        widget2.type_input.returnPressed.connect(
            lambda: self.edit_goods_title(widget2.goodsid.text(), widget2.title.text()))
        widget2.type_input.setMaximumSize(150, 30)

        hLayout3 = QtWidgets.QHBoxLayout()
        hLayout3.addWidget(widget2.type_btn)
        hLayout3.addWidget(widget2.type_lable)
        hLayout3.addWidget(widget2.type_input)
        hLayout3.setAlignment(QtCore.Qt.AlignLeft)
        vLayout.addLayout(hLayout3)
        vLayout.setContentsMargins(10, 2, 10, 2)
        widget2.setLayout(vLayout)
        widget2.setStyleSheet('''border:none;border-radius:0px;''')
        self.upload_table.setCellWidget(idx - 1, 3, widget2)

        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('')
        self.upload_table.setItem(idx - 1, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('')
        self.upload_table.setItem(idx - 1, 5, item)

        widget3 = QtWidgets.QWidget()
        widget3.good_edit_btn = QtWidgets.QPushButton()
        widget3.good_edit_btn.setText('编辑')
        widget3.good_edit_btn.clicked.connect(lambda: self.openEditWindow(data_list, goodid_in))
        widget3.good_edit_btn.setFont(font)
        widget3.good_edit_btn.setStyleSheet('border:none;background-color:#467AF3;color:white;border-radius:5px;')
        widget3.good_edit_btn.setFixedSize(80, 40)

        widget3.good_del_btn = QtWidgets.QPushButton()
        widget3.good_del_btn.setText("删除")
        widget3.good_del_btn.setFont(font)
        widget3.good_del_btn.setStyleSheet(
            'border:1px solid lightgray;background-color:white;color:gray;border-radius:5px;')
        widget3.good_del_btn.setFixedSize(80, 40)
        widget3.good_del_btn.clicked.connect(lambda: self.del_goods_fun(widget2.goodsid.text()))

        hLayout4 = QtWidgets.QHBoxLayout()
        # hLayout4.addWidget(widget3.good_edit_btn)
        hLayout4.addWidget(widget3.good_del_btn)
        hLayout4.setContentsMargins(5, 2, 5, 2)
        widget3.setLayout(hLayout4)
        widget3.setStyleSheet('''border:none;border-radius:0px;''')
        self.upload_table.setCellWidget(idx - 1, 6, widget3)

    def del_goods_fun(self, goods_id):
        for i in range(self.upload_table.rowCount()):
            widget = self.upload_table.cellWidget(i, 3)
            if widget:
                goodsidobj = widget.goodsid
                if goodsidobj and str(goods_id) == goodsidobj.text():
                    self.upload_table.removeRow(i)
                    break
        new_arr = []
        for goods in self.goods_list:
            if str(goods['id']) != str(goods_id):
                new_arr.append(goods)
        self.goods_list = new_arr

    def openEditWindow(self, data_list, current_id):
        self.editWindow = QMainWindow()
        self.ui = spjm.Ui_MainWindow()
        self.ui.setupUi(self.editWindow, data_list, current_id)
        self.center(self.editWindow)
        self.editWindow.setWindowIcon(QIcon("icon/logo.ico"))

        self.editWindow.show()

    def center(self, mainWindow):
        # 获取屏幕坐标系
        screen = QDesktopWidget().screenGeometry()
        # 获取窗口坐标系
        size = mainWindow.geometry()
        newLeft = int((screen.width() - size.width()) / 2)
        newTop = int((screen.height() - size.height()) / 2)
        mainWindow.move(newLeft, newTop)

    def open_taobao(self):
        th = Thread(target=httpBiz.open_taobao)
        th.daemon = True
        th.start()

    def refresh_shop_fun(self):
        th = Thread(target=self.refresh_shop_async)
        th.daemon = True
        th.start()

    def refresh_shop_async(self):
        for row in range(self.account_table.rowCount()):
            if row > 0:
                checkbox = self.account_table.cellWidget(row, 0).checkbox
                if checkbox.isChecked():
                    shop_name = self.account_table.item(row, 2).text()
                    account = self.account_table.item(row, 3).text()
                    httpBiz.refresh_shop(account)
                    self.shop_name_label.setText(shop_name)
                    data.set_val('current.shop', account)
                    data.save_cfg()
                    break

    def del_all_account(self):
        for row in range(self.account_table.rowCount()):
            if row > 0:
                checkbox = self.account_table.cellWidget(row, 0).checkbox
                if checkbox.isChecked():
                    account = self.account_table.item(row, 3).text()
                    self.delSingleShop(account, row)

    def account_check_all(self):
        for row in range(self.account_table.rowCount()):
            if row > 0:
                checkbox = self.account_table.cellWidget(row, 0).checkbox
                if self.check_all_account.isChecked():
                    checkbox.setCheckState(2)
                else:
                    checkbox.setCheckState(0)

    def add_account(self):
        # th = Thread(target=self.add_account_async)
        # th.daemon = True
        # th.start()

        self.accountth = AddAccountThreads()
        self.accountth.account_thread.connect(self.addtableRow)
        self.accountth.start()
        # self.add_account_async()

    def add_account_async(self):
        shop_name, account = httpBiz.get_shop_info('')
        if shop_name and account:
            login_dt = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
            info = {
                'shop_name': shop_name,
                'account': account,
                'login_dt': login_dt,
            }
            accounts = data.get_val('accounts')
            if accounts:
                js = json.loads(accounts)
            else:
                js = []
            js.append(info)
            js_str = json.dumps(js)
            data.set_val('accounts', js_str)
            data.save_cfg()
            self.addtableRow(shop_name, account, login_dt, False)

    def addtableRow(self, shop_name, account, login_dt, is_current_shop):
        self.account_table.setRowCount(self.account_table.rowCount() + 1)
        idx = self.account_table.rowCount()

        widget = QtWidgets.QWidget()
        widget.checkbox = QtWidgets.QCheckBox()
        if is_current_shop:
            widget.checkbox.setCheckState(2)
        widget.checkbox.setMaximumWidth(15)
        widget.checkbox.setMaximumHeight(15)

        # self.check_account = QtWidgets.QCheckBox()
        # self.check_account.setMaximumWidth(15)
        # self.check_account.setMaximumHeight(15)

        hLayout = QtWidgets.QHBoxLayout()
        hLayout.addWidget(widget.checkbox)
        hLayout.setContentsMargins(5, 2, 5, 2)
        widget.setLayout(hLayout)
        widget.setStyleSheet('''border:none;border-radius:0px;''')
        self.account_table.setCellWidget(idx - 1, 0, widget)

        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText(str(idx - 1))
        self.account_table.setItem(idx - 1, 1, item)

        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText(shop_name)
        self.account_table.setItem(idx - 1, 2, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText(account)
        self.account_table.setItem(idx - 1, 3, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('')
        self.account_table.setItem(idx - 1, 4, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('')
        self.account_table.setItem(idx - 1, 5, item)
        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)

        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText('')
        self.account_table.setItem(idx - 1, 6, item)

        item = QtWidgets.QTableWidgetItem()
        item.setTextAlignment(QtCore.Qt.AlignCenter)
        item.setFlags(
            QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
        item.setText(login_dt)
        self.account_table.setItem(idx - 1, 7, item)

        self.account_table.setCellWidget(idx - 1, 8, self.buttonForRow(account, idx - 1))

    def buttonForRow(self, phone, rowNum):
        widget = QtWidgets.QWidget()
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(10)

        # 打开店铺
        self.openShop = QtWidgets.QPushButton('打开店铺')
        self.openShop.setStyleSheet('''                                     
                                    text-align : center;
                                    background-color : white;
                                    height : 27px;
                                    border:1px solid blue;
                                    color:blue;
                                    border-radius:5px;
                                          ''')
        self.openShop.setFont(font)
        self.openShop.setMaximumWidth(70)
        self.openShop.clicked.connect(lambda: self.openShopAsync(phone))
        # 删除
        self.delete_shop_Btn = QtWidgets.QPushButton('删除')
        self.delete_shop_Btn.setStyleSheet(''' 
                                    text-align : center;
                                    background-color : white;
                                    height : 27px;
                                    border:1px solid red;
                                    color:red;
                                    border-radius:5px;
                                    ''')
        self.delete_shop_Btn.setFont(font)
        self.delete_shop_Btn.setMaximumWidth(70)
        self.delete_shop_Btn.clicked.connect(lambda: self.delSingleShop(phone, rowNum))
        hLayout = QtWidgets.QHBoxLayout()
        hLayout.addWidget(self.openShop)
        hLayout.addWidget(self.delete_shop_Btn)
        hLayout.setContentsMargins(5, 2, 5, 2)
        widget.setLayout(hLayout)
        widget.setStyleSheet('''border:none;border-radius:0px;''')
        return widget

    def delSingleShop(self, phone, rowNum):
        self.account_table.removeRow(rowNum)
        accounts = data.get_val('accounts')
        if accounts:
            js = json.loads(accounts)
        else:
            js = []
        new_arr = []
        for item in js:
            if str(item['account']) != str(phone):
                new_arr.append(item)
        js_str = json.dumps(new_arr)
        data.set_val('accounts', js_str)
        data.save_cfg()
        if os.path.exists(f'cache/{phone}.json'):
            os.remove(f'cache/{phone}.json')
        current_shop = str(data.get_val('current.shop')).strip()
        if current_shop == phone:
            data.set_val('current.shop', '')
            data.save_cfg()

    def openShopAsync(self, phone):
        th = Thread(target=httpBiz.openShop, args=(phone,))
        th.daemon = True
        th.start()

    def showAccountPanel(self):
        self.account_widget.show()
        self.clear_widget.hide()
        self.filter_widget.hide()
        self.publish_shop_widget.hide()
        self.upload_widget.hide()
        self.upload_template_widget.hide()

        self.activeMenu(self.menu_account_btn)
        self.disabledMenu(self.menu_upload_btn)
        self.disabledMenu(self.menu_pubulish_shop_btn)
        self.disabledMenu(self.menu_filter_btn)
        self.disabledMenu(self.menu_clear_btn)
        self.disabledMenu(self.menu_template_btn)

    def showupload_widget(self):
        self.account_widget.hide()
        self.clear_widget.hide()
        self.filter_widget.hide()
        self.publish_shop_widget.hide()
        self.upload_widget.show()
        self.upload_template_widget.hide()

        self.disabledMenu(self.menu_account_btn)
        self.activeMenu(self.menu_upload_btn)
        self.disabledMenu(self.menu_pubulish_shop_btn)
        self.disabledMenu(self.menu_filter_btn)
        self.disabledMenu(self.menu_clear_btn)
        self.disabledMenu(self.menu_template_btn)

        self.init_template_name()

    def showpublish_shop_widget(self):
        self.account_widget.hide()
        self.clear_widget.hide()
        self.filter_widget.hide()
        self.publish_shop_widget.show()
        self.upload_widget.hide()
        self.upload_template_widget.hide()

        self.disabledMenu(self.menu_account_btn)
        self.disabledMenu(self.menu_upload_btn)
        self.activeMenu(self.menu_pubulish_shop_btn)
        self.disabledMenu(self.menu_filter_btn)
        self.disabledMenu(self.menu_clear_btn)
        self.disabledMenu(self.menu_template_btn)

    def show_template_widget(self):
        self.account_widget.hide()
        self.clear_widget.hide()
        self.filter_widget.hide()
        self.publish_shop_widget.hide()
        self.upload_widget.hide()
        self.upload_template_widget.show()

        self.disabledMenu(self.menu_account_btn)
        self.disabledMenu(self.menu_upload_btn)
        self.activeMenu(self.menu_template_btn)
        self.disabledMenu(self.menu_filter_btn)
        self.disabledMenu(self.menu_clear_btn)
        self.disabledMenu(self.menu_pubulish_shop_btn)

        self.init_template_data()

    def showfilter_widget(self):
        self.account_widget.hide()
        self.clear_widget.hide()
        self.filter_widget.show()
        self.publish_shop_widget.hide()
        self.upload_widget.hide()
        self.upload_template_widget.hide()

        self.disabledMenu(self.menu_account_btn)
        self.disabledMenu(self.menu_upload_btn)
        self.disabledMenu(self.menu_pubulish_shop_btn)
        self.activeMenu(self.menu_filter_btn)
        self.disabledMenu(self.menu_clear_btn)
        self.disabledMenu(self.menu_template_btn)

    def showclear_widget(self):
        self.account_widget.hide()
        self.clear_widget.show()
        self.filter_widget.hide()
        self.publish_shop_widget.hide()
        self.upload_widget.hide()
        self.upload_template_widget.hide()

        self.disabledMenu(self.menu_account_btn)
        self.disabledMenu(self.menu_upload_btn)
        self.disabledMenu(self.menu_pubulish_shop_btn)
        self.disabledMenu(self.menu_filter_btn)
        self.activeMenu(self.menu_clear_btn)
        self.disabledMenu(self.menu_template_btn)

        accounts_str = str(data.get_val('accounts')).strip()
        if accounts_str:
            accounts = json.loads(accounts_str)
            self.select_shop_2.clear()
            current_clean_shop = str(data.get_val('current.clean.shop')).strip()
            idx = -1
            for i in range(len(accounts)):
                account = accounts[i]
                self.select_shop_2.addItem(account['shop_name'], account['account'])
                if current_clean_shop == str(account['account']):
                    self.shop_name_2.setText(account['shop_name'])
                    idx = i
            if idx > -1:
                self.select_shop_2.setCurrentIndex(idx)

    def init_template_name(self):
        self.template_combox.clear()
        self.template_combox.addItem('请选择模版')
        template_sets_str = data.get_val('template.sets')
        if template_sets_str:
            template_sets = json.loads(template_sets_str)
            for template_set in template_sets:
                self.template_combox.addItem(template_set['template_name'])
            current_template = str(data.get_val('current.template'))
            if not current_template:
                current_template = '请选择模版'
            self.template_combox.setCurrentText(current_template)

    def init_template_data(self):
        template_sets_str = data.get_val('template.sets')
        if template_sets_str:
            template_sets = json.loads(template_sets_str)
            self.refresh_template(template_sets)

    def refresh_template(self, template_sets):
        self.template_table.setRowCount(len(template_sets) + 1)
        for i in range(len(template_sets)):
            row = template_sets[i]
            template_name = str(row['template_name'])
            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            item.setText(str(i + 1))
            self.template_table.setItem(i + 1, 0, item)
            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            item.setText(template_name)
            self.template_table.setItem(i + 1, 1, item)
            item = QtWidgets.QTableWidgetItem()
            item.setTextAlignment(QtCore.Qt.AlignCenter)
            item.setFlags(
                QtCore.Qt.ItemIsDragEnabled | QtCore.Qt.ItemIsDropEnabled | QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
            item.setText(str(row['createTm']))
            self.template_table.setItem(i + 1, 2, item)
            self.template_table.setCellWidget(i + 1, 3, self.buttonForTemplate(template_name))

    def buttonForTemplate(self, template_name):
        font = QtGui.QFont()
        font.setFamily("微软雅黑")
        font.setPointSize(12)
        widget = QtWidgets.QWidget()
        widget.setStyleSheet('''background-color: white;border:none;border-radius:0px;''')
        widget.editbtn = QtWidgets.QPushButton()
        widget.editbtn.setText('查看/编辑')
        widget.editbtn.setFont(font)
        widget.editbtn.setStyleSheet('''border:none;background-color:#467AF3;border-radius:5px;color:white;''')
        widget.editbtn.setFixedSize(100, 30)
        widget.editbtn.clicked.connect(lambda: self.edit_template(template_name))

        widget.delbtn = QtWidgets.QPushButton()
        widget.delbtn.setText('删除')
        widget.delbtn.setFont(font)
        widget.delbtn.setStyleSheet(
            '''border:1px solid red;background-color:white;border-radius:5px;color:red;''')
        widget.delbtn.setFixedSize(100, 30)
        widget.delbtn.clicked.connect(lambda: self.del_template(template_name))

        hLayout = QtWidgets.QHBoxLayout()
        hLayout.addWidget(widget.editbtn)
        hLayout.addWidget(widget.delbtn)
        hLayout.setContentsMargins(10, 2, 10, 2)
        widget.setLayout(hLayout)
        return widget

    def edit_template(self, template_name):
        template_sets_str = data.get_val('template.sets')
        template_data = None
        if template_sets_str:
            template_sets = json.loads(template_sets_str)
            for template_set in template_sets:
                if template_set['template_name'] == template_name:
                    template_data = template_set
                    break
        if not template_data:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', f'当前模版【{template_name}】已不存在！').exec_()
            return
        else:
            self.openAddTemplateWindow(template_data=template_data)

    def del_template(self, template_name):
        template_sets_str = data.get_val('template.sets')
        if template_sets_str:
            template_sets = json.loads(template_sets_str)
            new_template_sets = []
            for template in template_sets:
                if template['template_name'] != template_name:
                    print(template['template_name'])
                    new_template_sets.append(template)
            data.set_val('template.sets', json.dumps(new_template_sets))
            data.save_cfg()
            self.refresh_template(new_template_sets)

    def activeMenu(self, btn):
        btn.setStyleSheet("text-align: left;\n"
                          "color:white;\n"
                          "border:none;\n"
                          "background-color:blue;\n"
                          "padding-left:20px;\n"
                          "border-radius:6px;")

    def disabledMenu(self, btn):
        btn.setStyleSheet("text-align: left;\n"
                          "color:#4F4F4F;\n"
                          "border:none;\n"
                          "background-color:none;\n"
                          "padding-left:20px;\n"
                          "border-radius:6px;")

    def edit_goods_type(self, id, text):
        for goods in self.goods_list:
            if str(goods['id']) == str(id):
                goods['cat_name'] = text
                self.updateCatThreads = UpdateCatThreads(str(goods['id']), goods['goodsType'], text)
                self.updateCatThreads.pic_thread.connect(self.update_cat_name_after)
                self.updateCatThreads.start()
                break

    def edit_goods_title(self, id, text):
        for goods in self.goods_list:
            if str(goods['id']) == str(id):
                goods['title'] = text
                break

    def update_cat_name_after(self):
        QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '类目更新完毕!').exec_()

    def upload_goods_fun(self):
        if not str(data.get_val('current.shop')):
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '请先选择要操作的店铺！').exec_()
            return
        up_goods_ids = []
        for i in range(self.upload_table.rowCount()):
            if i > 0:
                checkbox = self.upload_table.cellWidget(i, 0).checkbox
                if checkbox.isChecked():
                    goods_id = self.upload_table.cellWidget(i, 3).goodsid.text()
                    up_goods_ids.append(goods_id)
        template_name = self.template_combox.currentText()
        if not template_name or template_name == '请选择模版':
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '请选择模版后再上传').exec_()
            return
        template_sets_str = data.get_val('template.sets')
        template_data = None
        if template_sets_str:
            template_sets = json.loads(template_sets_str)
            for template_set in template_sets:
                if template_set['template_name'] == template_name:
                    template_data = template_set
                    break
        if not template_data:
            QtWidgets.QMessageBox(QtWidgets.QMessageBox.Warning, '提示', '当前模版已不存在，请重新选择模版！').exec_()
            return
        self.upload_goods_th = UploadGoodsThreads(self.goods_list, up_goods_ids, template_data, self.user)
        self.upload_goods_th.start_th.connect(self.upload_goods_fun_start)
        self.upload_goods_th.pic_thread.connect(self.upload_goods_fun_after)
        self.upload_goods_th.end_th.connect(self.upload_goods_fun_end)
        self.upload_goods_th.start()  # 使用子线程执行run里面的代码

    def getResultsById(self, result, goodsid):
        for item in result:
            if str(item['goods_id']) == str(goodsid):
                return item['state']
        return ''

    def upload_goods_fun_start(self):
        self.upload_goods.setDisabled(True)
        self.upload_goods.setStyleSheet("color:white;\n"
                                        "border:none;\n"
                                        "background-color:#addeff;\n"
                                        "border-radius:5px;")
        self.updateCurrentTemplate()
        self.upload_goods_progress.show()
        self.loading_label.show()
        self.upload_goods_progress.setValue(0)

    def upload_goods_fun_end(self):
        self.upload_goods_progress.hide()
        self.loading_label.hide()
        self.upload_goods.setDisabled(False)
        self.upload_goods.setStyleSheet("color:white;\n"
                                        "border:none;\n"
                                        "background-color:#477BF4;\n"
                                        "border-radius:5px;")

    def upload_goods_fun_after(self, info, pec, score):
        if score > 0:
            self.score_label.setText(str(score))
        self.upload_goods_progress.setValue(pec)
        ct = self.upload_table.rowCount()
        for i in range(1, ct):
            goodsid = self.upload_table.cellWidget(i, 3).goodsid.text()
            if goodsid:
                if str(info['goods_id']) == str(goodsid):
                    self.upload_table.item(i, 4).setText(str(info['state']))

                # text = self.getResultsById(result, goodsid.text())
                # if text:
                #     self.upload_table.item(i, 4).setText(text)

    def change_clean_shop(self):
        current_clean_shop_account = self.select_shop_2.currentData()
        current_clean_shop_name = self.select_shop_2.currentText()
        self.shop_name_2.setText(current_clean_shop_name)
        if current_clean_shop_account is None:
            current_clean_shop_account = ''
        data.set_val('current.clean.shop', str(current_clean_shop_account))
        data.save_cfg()


# 1.重写一个类
class MyThreads(QThread):
    def __init__(self, id_arr, user):
        super(MyThreads, self).__init__()
        self.id_arr = id_arr
        self.user = user

    processbar_start_th = pyqtSignal()
    processbar_end_th = pyqtSignal(list)
    # 4.创建信号
    pic_thread = pyqtSignal(list, int, int)

    # 2.设置休眠时间
    def run(self):
        self.processbar_start_th.emit()
        data_list = []
        ct = len(self.id_arr)
        for i in range(ct):
            id_obj = self.id_arr[i]
            id = id_obj['id']
            if not id:
                continue
            info = httpBiz.get_goods_content(id, id_obj['url_type'])
            if info:
                score = 0
                if id_obj['url_type'] != 'taobao':
                    flag, score = httpBiz.deductionsPoints(self.user['username'], str(self.user['cardCode']).strip(), 1)
                    if not flag:
                        score = 0
                pec = int(((i + 1) / ct) * 100)
                self.pic_thread.emit([info], pec, score)
                data_list.append(info)
        self.processbar_end_th.emit(data_list)  # 5.接受信号，并发送信号


# 1.重写一个类
class AddAccountThreads(QThread):
    # 4.创建信号
    account_thread = pyqtSignal(str, str, str, bool)

    # 2.设置休眠时间
    def run(self):
        shop_name, account = httpBiz.get_shop_info('')
        if shop_name and account:
            login_dt = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
            info = {
                'shop_name': shop_name,
                'account': account,
                'login_dt': login_dt,
            }
            accounts = data.get_val('accounts')
            if accounts:
                js = json.loads(accounts)
            else:
                js = []
            js.append(info)
            js_str = json.dumps(js)
            data.set_val('accounts', js_str)
            data.save_cfg()
            self.account_thread.emit(shop_name, account, login_dt, False)  # 5.接受信号，并发送信号


# 1.重写一个类
class UploadGoodsThreads(QThread):
    def __init__(self, goods_list, up_goods_ids, template_data, user):
        super(UploadGoodsThreads, self).__init__()
        self.goods_list = goods_list
        self.up_goods_ids = up_goods_ids
        self.template_data = template_data
        self.user = user

    # 4.创建信号
    start_th = pyqtSignal()
    pic_thread = pyqtSignal(dict, int, int)
    end_th = pyqtSignal()

    # 2.设置休眠时间
    def run(self):
        self.start_th.emit()
        playwright, browser, context, page1 = httpBiz.upload_goods_start(str(data.get_val('current.shop')))
        ct = len(self.up_goods_ids)
        idx = 0
        for goods in self.goods_list:
            if goods['id'] not in self.up_goods_ids:
                continue
            info = httpBiz.upload_goods_run(page1, goods, self.template_data)
            idx += 1
            pec = int((idx / ct) * 100)
            if info and info['state'] == '成功' and goods['goodsType'] == 'taobao':
                flag, score = httpBiz.deductionsPoints(self.user['username'], str(self.user['cardCode']).strip(), 1)
                httpBiz.save_tb_upload_record(goods['id'], goods['goodsType'])
                if not flag:
                    score = 0
            else:
                score = -1
            self.pic_thread.emit(info, pec, score)
        httpBiz.upload_goods_end(playwright, browser, context, page1)
        self.end_th.emit()
        #
        # result = httpBiz.upload_goods(str(data.get_val('current.shop')), self.goods_list,self.up_goods_ids)
        # if result:
        #     self.pic_thread.emit(result)  # 5.接受信号，并发送信号


# 1.重写一个类
class BanGoodsThreads(QThread):
    def __init__(self, info):
        super(BanGoodsThreads, self).__init__()
        self.info = info

    # 4.创建信号
    pic_thread = pyqtSignal(list, str)

    # 2.设置休眠时间
    def run(self):
        result = httpBiz.ban_goods(str(data.get_val('current.shop')), self.info)
        if result:
            self.pic_thread.emit(result, '已下架')  # 5.接受信号，并发送信号


# 1.重写一个类
class DelGoodsThreads(QThread):
    def __init__(self, info):
        super(DelGoodsThreads, self).__init__()
        self.info = info

    # 4.创建信号
    pic_thread = pyqtSignal(list, str)

    # 2.设置休眠时间
    def run(self):
        result = httpBiz.del_goods(str(data.get_val('current.shop')), self.info)
        if result:
            self.pic_thread.emit(result, '已删除')  # 5.接受信号，并发送信号


class UpdateCatThreads(QThread):
    def __init__(self, goods_id, goods_type, cat_name):
        super(UpdateCatThreads, self).__init__()
        self.goods_id = goods_id
        self.goods_type = goods_type
        self.cat_name = cat_name

    # 4.创建信号
    pic_thread = pyqtSignal()

    # 2.设置休眠时间
    def run(self):
        httpBiz.save_tb_cat_name(self.goods_id, self.goods_type, self.cat_name)
        self.pic_thread.emit()  # 5.接受信号，并发送信号
