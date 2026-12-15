# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'about_app_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.11.2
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialog, QDialogButtonBox,
    QLabel, QSizePolicy, QVBoxLayout, QWidget)

class Ui_AboutAppDialog(object):
    def setupUi(self, AboutAppDialog):
        if not AboutAppDialog.objectName():
            AboutAppDialog.setObjectName(u"AboutAppDialog")
        AboutAppDialog.resize(480, 540)
        AboutAppDialog.setMinimumSize(QSize(380, 0))
        self.verticalLayout = QVBoxLayout(AboutAppDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.iconLabel = QLabel(AboutAppDialog)
        self.iconLabel.setObjectName(u"iconLabel")
        self.iconLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.iconLabel)

        self.titleLabel = QLabel(AboutAppDialog)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.titleLabel)

        self.versionLabel = QLabel(AboutAppDialog)
        self.versionLabel.setObjectName(u"versionLabel")
        self.versionLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.versionLabel)

        self.descriptionLabel = QLabel(AboutAppDialog)
        self.descriptionLabel.setObjectName(u"descriptionLabel")
        self.descriptionLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.descriptionLabel.setWordWrap(True)

        self.verticalLayout.addWidget(self.descriptionLabel)

        self.techLabel = QLabel(AboutAppDialog)
        self.techLabel.setObjectName(u"techLabel")
        self.techLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.techLabel.setWordWrap(True)

        self.verticalLayout.addWidget(self.techLabel)

        self.noticeLabel = QLabel(AboutAppDialog)
        self.noticeLabel.setObjectName(u"noticeLabel")
        self.noticeLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.noticeLabel.setWordWrap(True)

        self.verticalLayout.addWidget(self.noticeLabel)

        self.buttonBox = QDialogButtonBox(AboutAppDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Close)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(AboutAppDialog)
        self.buttonBox.rejected.connect(AboutAppDialog.reject)
        self.buttonBox.accepted.connect(AboutAppDialog.accept)

        QMetaObject.connectSlotsByName(AboutAppDialog)
    # setupUi

    def retranslateUi(self, AboutAppDialog):
        AboutAppDialog.setWindowTitle(QCoreApplication.translate("AboutAppDialog", u"Sobre o YouTube Downloader", None))
        self.titleLabel.setText(QCoreApplication.translate("AboutAppDialog", u"<h2>YouTube Downloader</h2>", None))
        self.versionLabel.setText(QCoreApplication.translate("AboutAppDialog", u"Vers\u00e3o", None))
        self.descriptionLabel.setText(QCoreApplication.translate("AboutAppDialog", u"Baixe v\u00eddeos e \u00e1udios do YouTube (inclusive playlists) de forma simples: cole o link, escolha a pasta e o formato e pronto.\n"
"\n"
"Voc\u00ea pode usar uma qualidade fixa (do 240p ao melhor dispon\u00edvel, ou MP3) ou analisar o v\u00eddeo e escolher entre os formatos que ele realmente oferece, com o tamanho aproximado de cada um.", None))
        self.techLabel.setText(QCoreApplication.translate("AboutAppDialog", u"Feito com Python, PySide6 (Qt) e yt-dlp.\n"
"A convers\u00e3o e a jun\u00e7\u00e3o de \u00e1udio e v\u00eddeo usam o ffmpeg.", None))
        self.noticeLabel.setText(QCoreApplication.translate("AboutAppDialog", u"Use apenas para conte\u00fado que voc\u00ea tem o direito de baixar e respeite os termos do YouTube.", None))
    # retranslateUi

