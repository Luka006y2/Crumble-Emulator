# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPixmap, QBrush, QPen
from PySide6.QtWidgets import QGraphicsView, QGraphicsScene
import emulator.objects as emo
import gui.objects as objects
from gui.settings.settings_manager import SettingsManager
import miscellaneous.paths as pt

class SimulationView(QGraphicsView):
    status_message = Signal(str, int)
    def __init__(self, emulator: emo.RuntimeContextClass, settings: SettingsManager, parent=None):
        #TEST:
        self.cable_start_port = None
        self.temp_cable = None
        self.start_port = None
        self.end_port = None
        super().__init__(parent)
        
        self.main_emulator = emulator
        self.settings = settings
        
        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)

        self.scene.setSceneRect(-2000, -1000, 4000, 2000)

        self.centerOn(0, 0)
        
        self.setBackgroundBrush(QBrush(Qt.GlobalColor.white))
        
        self.setRenderHint(
            self.renderHints()
        )

        self.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        self.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )
        
        self.clock = objects.Clock()
        self.clock.start()

        self.fps_label = objects.FPSLabel(self.clock, self)
        if not settings.get_show_fps_counter:
            self.fps_label.hide()
        
        #Signal/Socket Connections (for settings):
        self.settings.show_fps_counter_changed.connect(self.toggle_fps_counter)
        self.settings.target_framerate_changed.connect(self.clock._change_target_framerate)
        
        #TODO: this would add itself when dragged from the left utils board
        crumble = objects.BoardItem(emulator.board, QPixmap(pt.BOARD_IMAGE))
        motor = objects.MotorItem(QPixmap(pt.MOTOR_IMAGE), QPixmap(pt.GEAR_IMAGE), self.scene, self.clock)
        self.main_emulator.unwired_components.append(motor.motor)
        self.scene.addItem(crumble)
        self.scene.addItem(motor)
        motor.setPos(500, 300)
        motor.setRotation(180.0)
        crumble.setPos(0, 0)
        
    #BREAKPOINT: Find out how to make this only apply when zooming in, not when moving around with trackpad
    def wheelEvent(self, event):
        self.setTransformationAnchor(self.ViewportAnchor.AnchorUnderMouse)
        angle = event.angleDelta().y()
        zoomFactor = 1 + (angle/1000)
        self.scale(zoomFactor, zoomFactor)
    
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            scene_pos = self.mapToScene(
                event.position().toPoint()
            )

            items = self.scene.items(scene_pos)
            # Ports take priority over cables.
            for item in items:
                if isinstance(item, objects.PortItem):
                    self.start_cable(item)
                    event.accept()
                    return

            # No port was clicked, so check for a cable.
            for item in items:
                if isinstance(item, objects.CableItem):
                    self.delete_cable(item)
                    event.accept()
                    return

        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self.temp_cable is not None:
            scene_pos = self.mapToScene(
                event.position().toPoint()
            )

            items = self.scene.items(scene_pos)

            port = None

            for item in items:
                if isinstance(item, objects.PortItem):
                    port = item
                    break

            if port is not None:
                # Snap to the center of the port
                end = port.sceneBoundingRect().center()
                
                #Change color if port connection is valid
                #TODO: Make port names more understandable
                if self.temp_cable.can_connect(port.port) == False:
                    self.temp_cable.setPen(QPen(Qt.GlobalColor.red,5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))
                    self.status_message.emit(f"Invalid connection! Can't connect {self.temp_cable.start_port.name} to {port.port.name}", 3000)
                elif self.temp_cable.can_connect(port.port) == True:
                    self.temp_cable.setPen(QPen(Qt.GlobalColor.green,5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))
                    self.status_message.emit("Valid connection", 1000)
                else:
                    self.temp_cable.setPen(QPen(Qt.GlobalColor.black,5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))
                    self.status_message.emit("", 0)
                
            else:
                # Follow the mouse normally
                end = scene_pos
                self.temp_cable.setPen(QPen(Qt.GlobalColor.black,5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))
                self.status_message.emit("", 0)
                

            self.temp_cable.set_end(end)

        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        #WILL raise exception if hitbox is not detected
        if event.button() == Qt.MouseButton.LeftButton:

            if self.temp_cable is not None:
                scene_pos = self.mapToScene(
                    event.position().toPoint()
                )
                
                items = self.scene.items(scene_pos)

                for item in items:
                    if isinstance(item, objects.PortItem):
                        #Try/Except to fix a bug that raises a nonessential exception: there may be a better way
                        try:
                            self.finish_cable(item)
                        except AttributeError:
                            pass
                        event.accept()
                        return
                    else:
                        self.cancel_cable()

                event.accept()
                return

        super().mouseReleaseEvent(event)

    def start_cable(self, port: objects.PortItem):
        self.cable_start_port = port

        start = port.sceneBoundingRect().center()
        
        self.temp_cable = objects.CableItem(
            start,
            start,
            port.port,
            None
        )

        self.scene.addItem(self.temp_cable)
        #Not sure why I need it but I do for it to work:
        self.start_port = port

    def finish_cable(self, end_port):
        #Should fix the try/except, TODO test it actually does
        if not self.temp_cable or not self.start_port: return
        self.temp_cable.end_port = end_port#.port
        self.temp_cable.setPen(QPen(Qt.GlobalColor.black,5,Qt.PenStyle.SolidLine,Qt.PenCapStyle.RoundCap))
        
        start_port = self.start_port.port
        finish_port = end_port.port
        
        #TODO: expand validation to include motor and +/- board pins
        if start_port not in self.main_emulator.board._ports:# emo.PortType.GENERAL_PIN:
            start_port, finish_port = finish_port, start_port

        connection_result = self.main_emulator.board.connect(start_port, finish_port)
        if connection_result:
            end = end_port.sceneBoundingRect().center()
            self.temp_cable.set_end(end)
            self.cable_start_port = None
            self.status_message.emit(f"Succesfully established connection between ports {start_port.name} and {finish_port.name}", 5000)
            
            #TODO: change value from "motor" to something more general other classes can use
            if finish_port.type == emo.PortType.MOTOR_POSITIVE:
                end_port.parentItem().motor.positive_port = finish_port
            elif finish_port.type == emo.PortType.MOTOR_NEGATIVE:
                end_port.parentItem().motor.negative_port = finish_port
                
            if end_port.parentItem().motor.positive_port and end_port.parentItem().motor.negative_port:
                self.main_emulator.resolve_connections()    #If I place it anywhere else, it doesn't work
                end_port.parentItem().can_run = True
        else:
            self.scene.removeItem(self.temp_cable)
        
        self.start_port = None
    
        self.temp_cable = None

    def cancel_cable(self):
        self.scene.removeItem(self.temp_cable)

        self.temp_cable = None
        self.cable_start_port = None
        self.start_port = None
    
    def delete_cable(self, item: objects.CableItem):
        #TODO: start_port should always be board
        if not item.start_port.type == emo.PortType.GENERAL_PIN:# or not item.start_port.type == emo.PortType.:
            item.start_port, item.end_port = item.end_port, item.start_port
        self.main_emulator.board.disconnect(item.start_port.port, item.end_port)
        item.start_port.parentItem().can_run = False
        #TODO: Try to get this two-line logic onto the emulator folder
        item.start_port.parentItem().motor.positive_port = None
        item.start_port.parentItem().motor.negative_port = None
        
        self.scene.removeItem(item)
        self.status_message.emit(f"Succesfully deleted connection between ports {item.start_port.port.name} and {item.end_port.name}", 5000)
    
    def toggle_fps_counter(self, value: bool):
        if value == True:
            self.fps_label.show()
            return
        self.fps_label.hide()