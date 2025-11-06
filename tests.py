from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtGui import QColor
from PyQt5.QtCore import Qt
import sys

class ScreenTint(QWidget):
    def __init__(self, color=(0, 0, 0), opacity=0.5):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool | Qt.WindowTransparentForInput)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)

        screen = QApplication.primaryScreen().geometry()
        self.setGeometry(screen)

        self.color = QColor(*color)
        self.opacity = opacity
        self.show()

    def paintEvent(self, event):
        from PyQt5.QtGui import QPainter
        painter = QPainter(self)
        self.color.setAlphaF(self.opacity)
        painter.fillRect(self.rect(), self.color)
        painter.end()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # Example: reddish tint, 40% opacity
    tint = ScreenTint(color=(255, 50, 150), opacity=0.4)
    sys.exit(app.exec_())