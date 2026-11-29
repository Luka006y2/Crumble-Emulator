from PySide6.QtWidgets import (
    QApplication,
    QGraphicsScene,
    QGraphicsView,
)
from PySide6.QtCore import QRectF
import sys


app = QApplication(sys.argv)

scene = QGraphicsScene()
scene.setSceneRect(QRectF(-500, -300, 1000, 600))

view = QGraphicsView(scene)
view.show()

sys.exit(app.exec())