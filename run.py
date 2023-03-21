from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import QApplication

from gui import MyApp

import sys

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyApp()

    p = window.palette()
    p.setColor(window.backgroundRole(), QColor(0, 0, 0))
    window.setPalette(p)

    window.show()
    sys.exit(app.exec_())
