from PySide6.QtWidgets import QGraphicsPixmapItem, QGraphicsEllipseItem, QGraphicsLineItem
from PySide6.QtGui import QPen      #BREAKPOINT: Deletion pending once debugging is ended
from PySide6.QtCore import Qt, QPointF, QRectF, QLineF, QSizeF
import emulator.objects
from abc import ABC

class PortItem(QGraphicsEllipseItem):
    def __init__(self, port: emulator.objects.Port, parent=None):
        super().__init__(-12.5, -12.5, 25, 25, parent)
        
        self.port = port
        self.setPen(QPen(Qt.GlobalColor.red, 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))

class CableItem(QGraphicsLineItem):
    def __init__(self, start, end, start_port: emulator.objects.Port, end_port: emulator.objects.Port):
        super().__init__(QLineF(start, end))
        self.start_port = start_port
        self.end_port = end_port

        self.setPen(QPen(Qt.GlobalColor.black,5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))

    def set_end(self, end):
        line = self.line()
        line.setP2(end)
        self.setLine(line)
    
    def can_connect(self, end_port: emulator.objects.Port) -> bool:
        return self.start_port.can_connect(end_port)

class BoardItem(QGraphicsPixmapItem):
    def __init__(self, board: emulator.objects.BoardClass, pixmap, parent=None):
        super().__init__(pixmap, parent)

        self.board = board
        self.ports = {}
        self.create_ports()

        # Pin.A: QPointF(38, 135),
        # Pin.B: QPointF(38, 180),
        # Pin.C: QPointF(168, 180),
        # Pin.D: QPointF(168, 135),
        # PortType.BOARD_POSITIVE_DOWN: QPointF(38, 85),
        # PortType.BOARD_POSITIVE_TOP: QPointF(38, 40),
        # PortType.BOARD_NEGATIVE_DOWN: QPointF(168, 85),
        # PortType.BOARD_NEGATIVE_TOP: QPointF(168, 40),
        # PortType.BOARD_M1_POSITIVE: QPointF(38, 230),
        # PortType.BOARD_M1_NEGATIVE: QPointF(38, 275),
        # PortType.BOARD_M2_POSITIVE: QPointF(168, 230),
        # PortType.BOARD_M2_NEGATIVE: QPointF(168, 275)
        # }
    
    def create_ports(self):
        RAW_POSITIONS = [QPointF(38, 135), QPointF(38, 180), QPointF(168, 180), QPointF(168, 135), QPointF(38, 40), QPointF(38, 85),
                         QPointF(168, 40), QPointF(168, 85), QPointF(38, 230), QPointF(168, 230), QPointF(38, 275), QPointF(168, 275)]
        PORT_POSITIONS = dict(zip(self.board._ports.values(), RAW_POSITIONS))
        #list(self.board._ports.keys()): x+1
        print(PORT_POSITIONS)
        
        #Temporarily here, for testing
        # for pin in self.board._ports:
        #     print(pin)
        
        for pin, position in PORT_POSITIONS.items():
            port = PortItem(pin, self)
            port.setPos(position)
            self.ports[pin] = port
            print(port.port.type)

class MotorItem(QGraphicsPixmapItem):
    def __init__(self, pixmap, parent=None):
        super().__init__(pixmap, parent)
        self.ports = {}
        self.create_ports()
    
    PORT_POSITIONS = {#dict(zip([emulator.objects.Port("MOTOR_POSITIVE", emulator.objects.PortType.MOTOR_POSITIVE, emulator.objects.DigitalState.HI), emulator.objects.Port("MOTOR_NEGATIVE", emulator.objects.PortType.MOTOR_NEGATIVE, emulator.objects.DigitalState.LO)], [QPointF(180, 30), QPointF(180, 95)]))
    
    #{
        emulator.objects.Port("MOTOR_POSITIVE", emulator.objects.PortType.MOTOR_POSITIVE, emulator.objects.DigitalState.HI): QPointF(180, 30),
        emulator.objects.Port("MOTOR_NEGATIVE", emulator.objects.PortType.MOTOR_NEGATIVE, emulator.objects.DigitalState.LO): QPointF(180,95),
        # PortType.MOTOR_POSITIVE: QPointF(180, 30),         #Positive pin
        # PortType.MOTOR_NEGATIVE: QPointF(180, 95)        #Negative pin
    }
    
    def create_ports(self):
        for pin, position in self.PORT_POSITIONS.items():
            port = PortItem(pin, self)
            port.setPos(position)
            self.ports[pin] = port