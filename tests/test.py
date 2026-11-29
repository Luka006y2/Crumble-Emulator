from abc import ABC
from dataclasses import dataclass
from enum import Enum, auto

class PortType(Enum):
    DIGITAL = auto()
    POSITIVE = auto()
    NEGATIVE = auto()
    MOTOR = auto()
    SERVO = auto()
    SPARKLE = auto()

class Node(ABC):
    required_ports = {
        "positive": PortType.POSITIVE,
        "negative": PortType.NEGATIVE,
    }

class Expression(Node): pass

class AddBlock(Expression):
    connected_ports = ["positive", "negative"]
    def check_requirements(self):
        for requirement in self.required_ports.keys():
            if requirement in self.connected_ports:
                print("Hi")
            else:
                print("Bye")
    
test_object = AddBlock()
print(test_object.check_requirements())