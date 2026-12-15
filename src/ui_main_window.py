# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QMenu,
    QMenuBar, QProgressBar, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(580, 400)
        MainWindow.setMinimumSize(QSize(580, 0))
        self.actionChooseFolder = QAction(MainWindow)
        self.actionChooseFolder.setObjectName(u"actionChooseFolder")
        self.actionOpenFolder = QAction(MainWindow)
        self.actionOpenFolder.setObjectName(u"actionOpenFolder")
        self.actionQuit = QAction(MainWindow)
        self.actionQuit.setObjectName(u"actionQuit")
        self.actionPasteUrl = QAction(MainWindow)
        self.actionPasteUrl.setObjectName(u"actionPasteUrl")
        self.actionClearUrl = QAction(MainWindow)
        self.actionClearUrl.setObjectName(u"actionClearUrl")
        self.actionStart = QAction(MainWindow)
        self.actionStart.setObjectName(u"actionStart")
        self.actionReanalyze = QAction(MainWindow)
        self.actionReanalyze.setObjectName(u"actionReanalyze")
        self.actionCancel = QAction(MainWindow)
        self.actionCancel.setObjectName(u"actionCancel")
        self.actionAboutApp = QAction(MainWindow)
        self.actionAboutApp.setObjectName(u"actionAboutApp")
        self.actionAboutMe = QAction(MainWindow)
        self.actionAboutMe.setObjectName(u"actionAboutMe")
        self.actionAboutQt = QAction(MainWindow)
        self.actionAboutQt.setObjectName(u"actionAboutQt")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.mainLayout = QVBoxLayout(self.centralwidget)
        self.mainLayout.setObjectName(u"mainLayout")
        self.urlLabel = QLabel(self.centralwidget)
        self.urlLabel.setObjectName(u"urlLabel")

        self.mainLayout.addWidget(self.urlLabel)

        self.urlInput = QLineEdit(self.centralwidget)
        self.urlInput.setObjectName(u"urlInput")

        self.mainLayout.addWidget(self.urlInput)

        self.playlistCheck = QCheckBox(self.centralwidget)
        self.playlistCheck.setObjectName(u"playlistCheck")

        self.mainLayout.addWidget(self.playlistCheck)

        self.folderLabel = QLabel(self.centralwidget)
        self.folderLabel.setObjectName(u"folderLabel")

        self.mainLayout.addWidget(self.folderLabel)

        self.folderRow = QHBoxLayout()
        self.folderRow.setObjectName(u"folderRow")
        self.folderInput = QLineEdit(self.centralwidget)
        self.folderInput.setObjectName(u"folderInput")

        self.folderRow.addWidget(self.folderInput)

        self.folderBtn = QPushButton(self.centralwidget)
        self.folderBtn.setObjectName(u"folderBtn")

        self.folderRow.addWidget(self.folderBtn)


        self.mainLayout.addLayout(self.folderRow)

        self.formatLabel = QLabel(self.centralwidget)
        self.formatLabel.setObjectName(u"formatLabel")

        self.mainLayout.addWidget(self.formatLabel)

        self.modeBox = QComboBox(self.centralwidget)
        self.modeBox.setObjectName(u"modeBox")

        self.mainLayout.addWidget(self.modeBox)

        self.buttonsRow = QHBoxLayout()
        self.buttonsRow.setObjectName(u"buttonsRow")
        self.downloadBtn = QPushButton(self.centralwidget)
        self.downloadBtn.setObjectName(u"downloadBtn")

        self.buttonsRow.addWidget(self.downloadBtn)

        self.reanalyzeBtn = QPushButton(self.centralwidget)
        self.reanalyzeBtn.setObjectName(u"reanalyzeBtn")

        self.buttonsRow.addWidget(self.reanalyzeBtn)

        self.cancelBtn = QPushButton(self.centralwidget)
        self.cancelBtn.setObjectName(u"cancelBtn")
        self.cancelBtn.setEnabled(False)

        self.buttonsRow.addWidget(self.cancelBtn)


        self.mainLayout.addLayout(self.buttonsRow)

        self.bar = QProgressBar(self.centralwidget)
        self.bar.setObjectName(u"bar")
        self.bar.setValue(0)

        self.mainLayout.addWidget(self.bar)

        self.statusLabel = QLabel(self.centralwidget)
        self.statusLabel.setObjectName(u"statusLabel")
        self.statusLabel.setWordWrap(True)

        self.mainLayout.addWidget(self.statusLabel)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 580, 30))
        self.menuArquivo = QMenu(self.menubar)
        self.menuArquivo.setObjectName(u"menuArquivo")
        self.menuDownload = QMenu(self.menubar)
        self.menuDownload.setObjectName(u"menuDownload")
        self.menuAjuda = QMenu(self.menubar)
        self.menuAjuda.setObjectName(u"menuAjuda")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuArquivo.menuAction())
        self.menubar.addAction(self.menuDownload.menuAction())
        self.menubar.addAction(self.menuAjuda.menuAction())
        self.menuArquivo.addAction(self.actionChooseFolder)
        self.menuArquivo.addAction(self.actionOpenFolder)
        self.menuArquivo.addSeparator()
        self.menuArquivo.addAction(self.actionQuit)
        self.menuDownload.addAction(self.actionPasteUrl)
        self.menuDownload.addAction(self.actionClearUrl)
        self.menuDownload.addSeparator()
        self.menuDownload.addAction(self.actionStart)
        self.menuDownload.addAction(self.actionReanalyze)
        self.menuDownload.addAction(self.actionCancel)
        self.menuAjuda.addAction(self.actionAboutApp)
        self.menuAjuda.addAction(self.actionAboutMe)
        self.menuAjuda.addSeparator()
        self.menuAjuda.addAction(self.actionAboutQt)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"YouTube Downloader", None))
        self.actionChooseFolder.setText(QCoreApplication.translate("MainWindow", u"Escolher pasta de destino...", None))
#if QT_CONFIG(shortcut)
        self.actionChooseFolder.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+O", None))
#endif // QT_CONFIG(shortcut)
        self.actionOpenFolder.setText(QCoreApplication.translate("MainWindow", u"Abrir pasta de destino", None))
#if QT_CONFIG(shortcut)
        self.actionOpenFolder.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+O", None))
#endif // QT_CONFIG(shortcut)
        self.actionQuit.setText(QCoreApplication.translate("MainWindow", u"Sair", None))
#if QT_CONFIG(shortcut)
        self.actionQuit.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Q", None))
#endif // QT_CONFIG(shortcut)
        self.actionPasteUrl.setText(QCoreApplication.translate("MainWindow", u"Colar URL", None))
#if QT_CONFIG(shortcut)
        self.actionPasteUrl.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+V", None))
#endif // QT_CONFIG(shortcut)
        self.actionClearUrl.setText(QCoreApplication.translate("MainWindow", u"Limpar URL", None))
#if QT_CONFIG(shortcut)
        self.actionClearUrl.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+L", None))
#endif // QT_CONFIG(shortcut)
        self.actionStart.setText(QCoreApplication.translate("MainWindow", u"Baixar", None))
#if QT_CONFIG(shortcut)
        self.actionStart.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Return", None))
#endif // QT_CONFIG(shortcut)
        self.actionReanalyze.setText(QCoreApplication.translate("MainWindow", u"Escolher outro formato", None))
#if QT_CONFIG(shortcut)
        self.actionReanalyze.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+R", None))
#endif // QT_CONFIG(shortcut)
        self.actionCancel.setText(QCoreApplication.translate("MainWindow", u"Cancelar download", None))
#if QT_CONFIG(shortcut)
        self.actionCancel.setShortcut(QCoreApplication.translate("MainWindow", u"Esc", None))
#endif // QT_CONFIG(shortcut)
        self.actionAboutApp.setText(QCoreApplication.translate("MainWindow", u"Sobre o app", None))
#if QT_CONFIG(shortcut)
        self.actionAboutApp.setShortcut(QCoreApplication.translate("MainWindow", u"F1", None))
#endif // QT_CONFIG(shortcut)
        self.actionAboutMe.setText(QCoreApplication.translate("MainWindow", u"Sobre mim", None))
        self.actionAboutQt.setText(QCoreApplication.translate("MainWindow", u"Sobre o Qt", None))
        self.urlLabel.setText(QCoreApplication.translate("MainWindow", u"URL do v\u00eddeo ou playlist:", None))
        self.urlInput.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Cole a URL do v\u00eddeo ou da playlist aqui...", None))
        self.playlistCheck.setText(QCoreApplication.translate("MainWindow", u"Baixar a playlist inteira (se o link for de playlist)", None))
        self.folderLabel.setText(QCoreApplication.translate("MainWindow", u"Pasta de destino:", None))
        self.folderBtn.setText(QCoreApplication.translate("MainWindow", u"Escolher pasta", None))
        self.formatLabel.setText(QCoreApplication.translate("MainWindow", u"Formato:", None))
        self.downloadBtn.setText(QCoreApplication.translate("MainWindow", u"Baixar", None))
        self.reanalyzeBtn.setText(QCoreApplication.translate("MainWindow", u"Escolher outro formato", None))
        self.cancelBtn.setText(QCoreApplication.translate("MainWindow", u"Cancelar", None))
        self.statusLabel.setText(QCoreApplication.translate("MainWindow", u"Pronto.", None))
        self.menuArquivo.setTitle(QCoreApplication.translate("MainWindow", u"&Arquivo", None))
        self.menuDownload.setTitle(QCoreApplication.translate("MainWindow", u"&Download", None))
        self.menuAjuda.setTitle(QCoreApplication.translate("MainWindow", u"A&juda", None))
    # retranslateUi

