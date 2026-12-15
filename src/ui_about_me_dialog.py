# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'about_me_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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

class Ui_AboutMeDialog(object):
    def setupUi(self, AboutMeDialog):
        if not AboutMeDialog.objectName():
            AboutMeDialog.setObjectName(u"AboutMeDialog")
        AboutMeDialog.resize(500, 400)
        AboutMeDialog.setMinimumSize(QSize(500, 0))
        self.verticalLayout = QVBoxLayout(AboutMeDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.photoLabel = QLabel(AboutMeDialog)
        self.photoLabel.setObjectName(u"photoLabel")
        self.photoLabel.setMinimumSize(QSize(150, 150))
        self.photoLabel.setMaximumSize(QSize(16777215, 150))
        self.photoLabel.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.photoLabel)

        self.nameLabel = QLabel(AboutMeDialog)
        self.nameLabel.setObjectName(u"nameLabel")
        self.nameLabel.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.nameLabel)

        self.rolesLabel = QLabel(AboutMeDialog)
        self.rolesLabel.setObjectName(u"rolesLabel")
        self.rolesLabel.setAlignment(Qt.AlignCenter)
        self.rolesLabel.setWordWrap(True)

        self.verticalLayout.addWidget(self.rolesLabel)

        self.linksLabel = QLabel(AboutMeDialog)
        self.linksLabel.setObjectName(u"linksLabel")
        self.linksLabel.setAlignment(Qt.AlignCenter)
        self.linksLabel.setOpenExternalLinks(True)
        self.linksLabel.setTextInteractionFlags(Qt.LinksAccessibleByMouse|Qt.TextSelectableByMouse)

        self.verticalLayout.addWidget(self.linksLabel)

        self.buttonBox = QDialogButtonBox(AboutMeDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.Close)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(AboutMeDialog)
        self.buttonBox.rejected.connect(AboutMeDialog.reject)
        self.buttonBox.accepted.connect(AboutMeDialog.accept)

        QMetaObject.connectSlotsByName(AboutMeDialog)
    # setupUi

    def retranslateUi(self, AboutMeDialog):
        AboutMeDialog.setWindowTitle(QCoreApplication.translate("AboutMeDialog", u"Sobre mim", None))
        self.photoLabel.setText("")
        self.nameLabel.setText(QCoreApplication.translate("AboutMeDialog", u"<h2>Eliandro S\u00e9rgio</h2>", None))
        self.rolesLabel.setText(QCoreApplication.translate("AboutMeDialog", u"Desenvolvedor Backend  \u2022  Desenvolvedor Python  \u2022  Analista de Dados", None))
        self.linksLabel.setText(QCoreApplication.translate("AboutMeDialog", u"<p align=\"center\">GitHub: <a href=\"https://github.com/eliandrosergio\">eliandrosergio</a><br/>Portf\u00f3lio: <a href=\"https://eliandro.ngolabyte.ao\">eliandro.ngolabyte.ao</a><br/>Email: <a href=\"mailto:eliandro@ngolabyte.ao\">eliandro@ngolabyte.ao</a></p>", None))
    # retranslateUi

