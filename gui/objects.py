# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

from PySide6.QtWidgets import QGraphicsPixmapItem, QGraphicsEllipseItem, QGraphicsLineItem, QWidget, QLabel, QDialog
from PySide6.QtGui import QPen, QBrush, QColor, QPainterPath      #BREAKPOINT: Deletion pending once debugging is ended
from PySide6.QtCore import Qt, QPointF, QRectF, QLineF, QSizeF, QTimer, QObject, Signal
import emulator.objects
from abc import ABC
import time
import logging

logger = logging.getLogger("[GUI_OBJECTS]")
logging.basicConfig(filename="logs.log", encoding='UTF-8', level=logging.DEBUG, format='[%(levelname)s] %(name)s @ %(asctime)s: %(message)s')

class Clock(QObject):
    tick = Signal(float)
    gui_fps_update = Signal(float)
    
    def __init__(self, fps_update_interval = 0.25, target_fps = 60, parent=None):
        super().__init__(parent)
        self.target_fps = target_fps
        self.interval = 1 / target_fps
        
        self.actual_fps = 0
        self.delta_time = 0.0

        self._last_frame = None
        self._next_frame = None

        self._fps_alpha = 0.1
        self.smoothed_delta_time = 0.0
        
        self.fps_update_interval = fps_update_interval
        self.time_since_fps_emit = 0.0
        
        self._timer = QTimer(self)
        self._timer.setTimerType(Qt.TimerType.PreciseTimer)
        self._timer.setSingleShot(True)
        self._timer.timeout.connect(self._on_tick)
        
        logger.debug("GUI clock __init__ completed.")
    
    def start(self):
        if self._timer.isActive():
            return

        now = time.perf_counter()

        self._last_frame = now
        self._next_frame = now + self.interval

        self._timer.start(0)
        
        logger.debug("GUI clock started.")
    
    def stop(self):
        self._timer.stop()
        logger.debug("GUI clock stopped.")
    
    def _on_tick(self):
        now = time.perf_counter()

        self.delta_time = now - self._last_frame
        self._last_frame = now

        if self.delta_time > 0:
            instant_fps = 1.0 / self.delta_time

            if self.actual_fps == 0:
                self.actual_fps = instant_fps
            else:
                self.actual_fps += self._fps_alpha * (
                    instant_fps - self.actual_fps
                )

        self.tick.emit(self.delta_time)

        self.time_since_fps_emit += self.delta_time
        if self.time_since_fps_emit >= self.fps_update_interval:
            self.gui_fps_update.emit(self.actual_fps)
            self.time_since_fps_emit = 0.0
        
        self._next_frame += self.interval

        now = time.perf_counter()

        if self._next_frame <= now:
            self._next_frame = now + self.interval

        remaining = self._next_frame - now

        delay_ms = max(1, round(remaining * 1000))

        self._timer.start(delay_ms)

class FPSLabel(QWidget):
    def __init__(self, clock: Clock, parent=None):
        super().__init__(parent)
        self.clock = clock
        
        self.fps_label = QLabel("FPS: XX", self)
        self.fps_label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.fps_label.setStyleSheet(
            "background-color: rgba(0, 0, 0, 160);"
            "color: #00FF00;"
            "font-family: monospace;"
            "font-size: 13px;"
            "padding: 4px 8px;"
            "border-radius: 4px;"
        )
        self.fps_label.move(10, 10)
        
        self.clock.gui_fps_update.connect(self.fps_update)
        
    def fps_update(self, fps: float):
        self.fps_label.setText(f"FPS: {fps:.1f}")
        self.fps_label.adjustSize()
        ratio = fps / self.clock.target_fps
        #TODO: Would like to tune this to specific FPS tracks
        if ratio >= 0.8:        #48-60FPS
            color = "#00FF00"
        elif ratio >= 0.4:      #24-48 FPS
            color = "#FFD700"
        else:                   #o-24 FPS (this one was obvious)
            color = "#FF4444"
        
        self.fps_label.setStyleSheet(
            f"background-color: rgba(0, 0, 0, 160);"
            f"color: {color};"
            f"font-family: monospace;"
            f"font-size: 13px;"
            f"font-weight: bold;"
            f"padding: 4px 8px;"
            f"border-radius: 4px;"
        )
    
    def resizeEvent(self, event):
        super().resizeEvent(event)
        margin = 10
        x = self.width() - self.fps_label.width() - margin
        self.fps_label.move(max(margin, x), margin)

class AboutDialogue(QDialog):
    def __init__(self, parent=None): pass

class GearImage(QGraphicsPixmapItem):
    def __init__(self, pixmap, clock: Clock, motor: emulator.objects.Motor, parent=None):
        super().__init__(pixmap, parent)
        self.setTransformationMode(Qt.TransformationMode.SmoothTransformation)
        self.setTransformOriginPoint(self.boundingRect().center())
        self.setScale(0.35)
        self.setZValue(255.0)
        self.clock = clock
        self.motor = motor
        
        self.angular_speed = 0
        
        self.angle = 0.0
        
    def update_rotation(self, delta_time):
        self.angle = (self.angle + self.angular_speed * delta_time) % 360

        self.setRotation(self.angle)
    
    def update_speed(self):
        if self.motor.state.action == emulator.objects.MotorAction.FORWARD:
            self.angular_speed = self.motor.state.speed
            return
        if self.motor.state.action == emulator.objects.MotorAction.REVERSE:
            self.angular_speed = -self.motor.state.speed
            return
        self.angular_speed = 0
    
    #TODO: Check this works and I forgot nothing
    def delete(self):
        self.scene
        self.clock.tick.disconnect(self.update_rotation)
        logger.debug(f"Object deleted: GearImage ({self})")
        
class PortItem(QGraphicsEllipseItem):
    def __init__(self, port: emulator.objects.Port, parent=None):
        super().__init__(-12.5, -12.5, 25, 25, parent)
        
        self.port = port
        self.setPen(QPen(Qt.GlobalColor.red, 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))

class CableItem(QGraphicsLineItem):
    def __init__(self, start, end, start_port: PortItem, end_port: PortItem):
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

    def create_ports(self):
        RAW_POSITIONS = [QPointF(38, 135), QPointF(38, 180), QPointF(168, 180), QPointF(168, 135), QPointF(38, 40), QPointF(38, 85),
                         QPointF(168, 40), QPointF(168, 85), QPointF(38, 230), QPointF(168, 230), QPointF(38, 275), QPointF(168, 275)]
        PORT_POSITIONS = dict(zip(self.board._ports.values(), RAW_POSITIONS))
        
        for emulator_port, position in PORT_POSITIONS.items():
            visual_port = PortItem(emulator_port, self)
            visual_port.setPos(position)
            self.ports[emulator_port] = visual_port

#TODO: Motor could actually add itself onto the scene...
#TODO: Get self.motor into the runtime_context, reference SAME object
class MotorItem(QGraphicsPixmapItem):
    def __init__(self, pixmap, gear_pixmap, scene, clock: Clock, parent=None):
        super().__init__(pixmap, parent)
        self.gear_pixmap = gear_pixmap
        self.scene = scene
        self.clock = clock
        self.motor = emulator.objects.Motor(state=emulator.objects.MotorState(emulator.objects.MotorAction.FORWARD, 50))
        
        self.can_run = False
        
        self.ports = {}
        self.create_ports()
        self.create_gear()
        self.clock.tick.connect(self.on_tick)
    PORT_POSITIONS = {
        emulator.objects.Port("MOTOR_POSITIVE", emulator.objects.PortType.MOTOR_POSITIVE, emulator.objects.DigitalState.HI): QPointF(180, 30),
        emulator.objects.Port("MOTOR_NEGATIVE", emulator.objects.PortType.MOTOR_NEGATIVE, emulator.objects.DigitalState.LO): QPointF(180,95),
    }
    
    def create_ports(self):
        for emulator_port, position in self.PORT_POSITIONS.items():
            visual_port = PortItem(emulator_port, self)
            visual_port.setPos(position)
            self.ports[emulator_port] = visual_port
    
    def create_gear(self):
        self.gear = GearImage(self.gear_pixmap, self.clock, self.motor)
        self.gear.setPos(QPointF(330, 180))
        self.scene.addItem(self.gear)
    
    def on_tick(self, delta_time):
        #Not sure if this counts as slow, considerate, busy wait
        if self.can_run:
            self.gear.update_speed()
            self.gear.update_rotation(delta_time)
            return
        return
        #TODO: Consider slowing down
    
    def delete(self):
        self.gear.delete()
        self.scene.removeItem(self.gear)
        self.scene.removeItem(self)
        logger.debug(f"Object deleted: MotorItem ({self})")
        #TODO: Heard I must disconnect from clock before deleting