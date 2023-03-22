from PyQt5.QtGui import QPainter, QColor
from PyQt5.QtWidgets import QWidget


class Led(QWidget):
    def __init__(self):
        super().__init__()

        self.setFixedSize(20, 20)  # Set the size of the LED widget

        self._value = 0

    def set_value(self, value):
        self._value = value
        self.update()  # Schedule a repaint of the widget

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        if self._value == 1:
            brush_color = QColor(255, 0, 0)
        else:
            brush_color = QColor(50, 50, 50)

        painter.setBrush(brush_color)
        painter.drawEllipse(self.rect())
