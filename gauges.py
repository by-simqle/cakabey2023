from PyQt5.QtCore import Qt, QPoint, QRectF
from PyQt5.QtGui import QFont, QColor, QPainter, QPolygon
from PyQt5.QtWidgets import QWidget


class CustomGauge(QWidget):
    def __init__(self, min_val=-90, max_val=90):
        super().__init__()

        self.setFixedSize(200, 200)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QColor(0, 0, 0))
        self.setPalette(p)

        self.font = QFont('Consolas', 14)

        self.min_val = min_val
        self.max_val = max_val
        self.current_val = 0

    def set_value(self, value):
        self.current_val = value
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        painter.setPen(QColor(51, 255, 51))

        painter.setBrush(Qt.NoBrush)
        painter.setPen(QColor(51, 255, 51))
        painter.setFont(self.font)

        painter.drawArc(QRectF(10, 10, 180, 180), -45 * 16, 270 * 16)

        painter.save()
        painter.translate(QPoint(100, 100))
        painter.rotate(self.current_val)
        painter.drawPolygon(QPolygon([QPoint(-2, 0), QPoint(0, -85), QPoint(2, 0)]))
        painter.restore()

        painter.drawText(QRectF(0, 150, 200, 50), Qt.AlignCenter, str(self.current_val))
