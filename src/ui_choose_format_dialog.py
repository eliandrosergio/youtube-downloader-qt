# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'choose_format_dialog.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QLabel, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_ChooseFormatDialog(object):
    def setupUi(self, ChooseFormatDialog):
        if not ChooseFormatDialog.objectName():
            ChooseFormatDialog.setObjectName(u"ChooseFormatDialog")
        ChooseFormatDialog.resize(480, 140)
        ChooseFormatDialog.setMinimumSize(QSize(480, 0))
        self.verticalLayout = QVBoxLayout(ChooseFormatDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.titleLabel = QLabel(ChooseFormatDialog)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setWordWrap(True)

        self.verticalLayout.addWidget(self.titleLabel)

        self.combo = QComboBox(ChooseFormatDialog)
        self.combo.setObjectName(u"combo")

        self.verticalLayout.addWidget(self.combo)

        self.buttonBox = QDialogButtonBox(ChooseFormatDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(ChooseFormatDialog)
        self.buttonBox.accepted.connect(ChooseFormatDialog.accept)
        self.buttonBox.rejected.connect(ChooseFormatDialog.reject)

        QMetaObject.connectSlotsByName(ChooseFormatDialog)
    # setupUi

    def retranslateUi(self, ChooseFormatDialog):
        ChooseFormatDialog.setWindowTitle(QCoreApplication.translate("ChooseFormatDialog", u"Escolher formato", None))
        self.titleLabel.setText(QCoreApplication.translate("ChooseFormatDialog", u"Escolha o formato para baixar:", None))
    # retranslateUi

