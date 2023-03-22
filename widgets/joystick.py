from PyQt5.QtCore import Qt, QPoint, QRectF
from PyQt5.QtGui import QFont, QColor, QPainter
from PyQt5.QtWidgets import QWidget


class Joystick(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedSize(200, 200)

        self.setAutoFillBackground(True)
        p = self.palette()
        p.setColor(self.backgroundRole(), QColor(0, 0, 0))
        self.setPalette(p)

        self.font = QFont('Consolas', 14)

        self.current_x = 0
        self.current_y = 0

    def set_value(self, x, y):
        self.current_x = x
        self.current_y = y
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        painter.setPen(QColor(51, 255, 51))

        painter.setBrush(Qt.NoBrush)
        painter.setPen(QColor(51, 255, 51))
        painter.setFont(self.font)

        painter.drawEllipse(QRectF(10, 10, 180, 180))
        painter.drawEllipse(QRectF(50, 50, 100, 100))

        painter.save()
        painter.translate(QPoint(100, 100))
        painter.drawEllipse(QRectF(-5, -5, 10, 10))
        painter.restore()

        x_pos = float(100 - (self.current_x * 50))
        y_pos = float(100 - (self.current_y * 50))

        painter.save()
        painter.translate(QPoint(int(x_pos), int(y_pos)))
        brush_color = QColor(51, 255, 51, 50)
        painter.setBrush(brush_color)
        painter.drawEllipse(QRectF(-30, -30, 60, 60))
        painter.restore()

        painter.drawText(QRectF(0, 150, 200, 50), Qt.AlignCenter, f'X: {self.current_x}, Y: {self.current_y}')
