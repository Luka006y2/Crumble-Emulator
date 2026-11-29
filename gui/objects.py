from PySide6.QtWidgets import QGraphicsPixmapItem, QGraphicsEllipseItem, QGraphicsLineItem
from PySide6.QtGui import QPen      #BREAKPOINT: Deletion pending once debugging is ended
from PySide6.QtCore import Qt, QPointF, QRectF, QLineF, QSizeF
from emulator.objects import Pin, PortType
from abc import ABC

class PortItem(QGraphicsEllipseItem):
    def __init__(self, port, parent=None):
        super().__init__(-12.5, -12.5, 25, 25, parent)
        
        self.port = port
        self.setPen(QPen(Qt.GlobalColor.red, 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))

class CableItem(QGraphicsLineItem):
    def __init__(self, start, end, start_port, end_port):
        super().__init__(QLineF(start, end))
        self.start_port = start_port
        self.end_port = end_port

        self.setPen(QPen(Qt.GlobalColor.black,5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))

    def set_end(self, end):
        line = self.line()
        line.setP2(end)
        self.setLine(line)

class BoardItem(QGraphicsPixmapItem):
    def __init__(self, pixmap, parent=None):
        super().__init__(pixmap, parent)
    
        self.ports = {}
        self.create_ports()

    PORT_POSITIONS = {
    Pin.A: QPointF(38, 135),
    Pin.B: QPointF(38, 180),
    Pin.C: QPointF(168, 180),
    Pin.D: QPointF(168, 135),
    PortType.BOARD_POSITIVE_DOWN: QPointF(38, 85),
    PortType.BOARD_POSITIVE_TOP: QPointF(38, 40),
    PortType.BOARD_NEGATIVE_DOWN: QPointF(168, 85),
    PortType.BOARD_NEGATIVE_TOP: QPointF(168, 40),
    PortType.BOARD_M1_POSITIVE: QPointF(38, 230),
    PortType.BOARD_M1_NEGATIVE: QPointF(38, 275),
    PortType.BOARD_M2_POSITIVE: QPointF(168, 230),
    PortType.BOARD_M2_NEGATIVE: QPointF(168, 275)
}
    
    def create_ports(self):
        for pin, position in self.PORT_POSITIONS.items():
            port = PortItem(pin, self)
            port.setPos(position)
            self.ports[pin] = port

class MotorItem(QGraphicsPixmapItem):
    def __init__(self, pixmap, parent=None):
        super().__init__(pixmap, parent)
        self.ports = {}
        self.create_ports()
    
    PORT_POSITIONS = {
        PortType.MOTOR_POSITIVE: QPointF(180, 30),         #Positive pin
        PortType.MOTOR_NEGATIVE: QPointF(180, 95)        #Negative pin
    }
    
    def create_ports(self):
        for pin, position in self.PORT_POSITIONS.items():
            port = PortItem(pin, self)
            port.setPos(position)
            self.ports[pin] = port