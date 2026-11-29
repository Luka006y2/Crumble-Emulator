from enum import Enum, auto
from dataclasses import dataclass
from PySide6.QtCore import Signal

class EmulatorState(Enum):
    NO_FILE = auto()
    SETUP = auto()
    RUNNING = auto()
    PAUSED = auto()

class Emulator:
    def __init__(self):
        self.state = EmulatorState.SETUP

    state_changed = Signal(EmulatorState)
    def start(self):
        if self.state != EmulatorState.SETUP:
            return

        self.state = EmulatorState.RUNNING
    def pause(self):
        if self.state != EmulatorState.RUNNING:
            return

        self.state = EmulatorState.PAUSED

    def reset(self):
        self.state = EmulatorState.SETUP


emulator = Emulator()

print(emulator.get_state())
emulator.pause
print(emulator.get_state())