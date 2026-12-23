# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

from abc import ABC
from enum import Enum, auto, Flag
from dataclasses import dataclass, field
from time import monotonic
from random import randint

class BlockProcessingError(Exception): pass

class DigitalState(Enum):
    """Digital states available for pins in the Crumble board resembling binary states
    State: HI (1) | LO (0)"""
    HI = 1
    LO = 0

class PortType(Flag):
    POWER_POSITIVE = auto()
    POWER_NEGATIVE = auto()
    LOGIC = auto()

    MOTOR_POSITIVE = auto()
    MOTOR_NEGATIVE = auto()
    
    GENERAL_PIN = POWER_NEGATIVE | POWER_POSITIVE | LOGIC

#(eq=False): "Don't fix it if it ain't broken"
@dataclass(eq=False)
class Port:
    name: str
    type: PortType
    state: DigitalState

    def can_connect(self, other: "Port") -> bool:   #This forward reference thing is quite handy
        if (self.type == PortType.POWER_POSITIVE and other.type == PortType.POWER_NEGATIVE) or (self.type == PortType.POWER_NEGATIVE and other.type == PortType.POWER_POSITIVE):
            return False
        elif self == other:
            return False
        elif (self.type == PortType.MOTOR_NEGATIVE and other.type != PortType.MOTOR_NEGATIVE) or (self.type == PortType.MOTOR_POSITIVE and other.type != PortType.MOTOR_POSITIVE):
            return False
        elif self.type == PortType.GENERAL_PIN and other.type == PortType.GENERAL_PIN:
            return False
        return bool(self.type & other.type)     #Okay, so 'and' and '&' were never actually the same thing...

@dataclass
class Wire:
    start: Port
    end: Port

    @property
    def is_valid(self) -> bool:
        return self.start.can_connect(self.end)

class MotorNumber(Enum):
    """Motors pins available in the Crumble board
    Motor Number: M1 | M2"""
    M1 = 1
    M2 = 2

#TODO: Building Motor based on the GUI cables, should still be given "state" by the parser
@dataclass
class Motor:
    positive_port: Port | None = None
    negative_port: Port | None = None
    state: MotorState | None = None
    number: MotorNumber | None = None
    required_ports = [positive_port, negative_port]
    
    def get_state(self) -> MotorState:
        return self.state
    
    def set_state(self, state: MotorState) -> None:
        self.state = state
    
@dataclass
class Servo:
    positive_port: Port | None = None
    negative_port: Port | None = None
    logic_port: Port | None = None
    servo_type: ServoType | None = None
    state: ServoState | None = None
    required_ports = [positive_port, negative_port, logic_port]
    
    def check_valid_connection(self) -> bool:
        if self.positive_port.type == PortType.POWER_POSITIVE and self.negative_port.type == PortType.POWER_NEGATIVE and self.logic_port.type == PortType.GENERAL_PIN:
            return True
        return False
    
    def get_state(self) -> ServoState:
        return self.state
    
    def set_state(self, state: ServoState) -> None:
        self.state = state

@dataclass
class Sparkle:
    positive_port_in: Port | None = None
    negative_port_in: Port | None = None
    logic_port_in: Port | None = None
    positive_port_out: Port | None = None
    negative_port_out: Port | None = None
    logic_port_out: Port | None = None
    state: SparkleState | None = None
    required_ports = [positive_port_in, negative_port_in, logic_port_in]
    
    def check_valid_connection(self) -> bool:
        if self.positive_port.type == PortType.POWER_POSITIVE and self.negative_port.type == PortType.POWER_NEGATIVE and self.logic_port.type == PortType.GENERAL_PIN and self.logic_port.name == "D":
            return True
        return False
    

class MotorAction(Enum):
    """Actions availble for motors in the Crumble board
    Action: FORWARD | REVERSE | STOP"""
    FORWARD = "FORWARD"
    REVERSE = "REVERSE"
    STOP = "STOP"

class Connections(Enum):
    """Digital components supported by the program for connection via logic pins."""
    LED = "LED"
    SPARKLE = "SPARKLE"
    SERVO = "SERVO"
    DISTANCE = "DISTANCE"
    NONE = "NONE"

@dataclass
class MotorState:
    """Used as part of the board.set_motor_state function to set the state of a motor. ARG Speed is optional if ARG action
    is STOP"""
    action: MotorAction = MotorAction.STOP
    speed: int = 0

class ServoType(Enum):
    """Types of servos available in the Crumble board
    Type: DEG_270 | SG92R"""
    DEG_270 = 270
    SG92R = "Not sure"
#BREAKPOINT: Find difference between DEG_270 adn SG92R modes

class Expression(ABC):
    """Abstract class from where every expression inherits for organization purposes
    EXPRESSION: piece of code that produces a value"""
    def evaluate(self, context: RuntimeContextClass):
        raise NotImplementedError

@dataclass
class Variable(Expression):
    """Expression whose value may or may not change during execution, thus acting as both a constant expression and variable"""
    name: str
    value: int
    def _initialize(self, context: RuntimeContextClass) -> None:
        if self.name not in context._variables.keys():
            context.set_variable_value(self.name, self.value)

    def evaluate(self, context: RuntimeContextClass) -> int:
        self._initialize(context)
        return context.get_variable_value(self.name)

@dataclass
class InputSocket:
    default_value: int
    connected_expression: Expression | None = None
    def evaluate(self, context):
        if self.connected_expression is not None:
            return self.connected_expression.evaluate(context)
        return self.default_value#.evaluate(context)

#BREAKPOINT: Find what the default angle should be on a servo
@dataclass
class ServoState:
    """Class defining the state of a servomotor, containing the angle and type of such"""
    angle: int = 0
    mode: ServoType | None = None

@dataclass
class SparkleState:
    """Class defining the state of a sparkle, containing the current set of RGB values and address"""
    red: int
    green: int
    blue: int

@dataclass
class Program:
    language: str
    version: str
    statements: list = field(default_factory=list)

#BREAKPOINT: Added support for PortType as a test to fix a bug, see if it is needed later
@dataclass
class BoardClass:
    _ports: dict[str, Port] = field(default_factory=dict)
    _wires: list[Wire] = field(default_factory=list)
    
    def __post_init__(self):
        for pin in ("A", "B", "C", "D"):
            self._add_port(pin, PortType.GENERAL_PIN, DigitalState.LO)
        
        for pin in ("BOARD_POSITIVE_TOP", "BOARD_POSITIVE_DOWN"):
            self._add_port(pin, PortType.POWER_POSITIVE, DigitalState.HI)
        
        for pin in ("BOARD_NEGATIVE_TOP", "BOARD_NEGATIVE_DOWN"):
            self._add_port(pin, PortType.POWER_NEGATIVE, DigitalState.LO)
        
        for pin in ("BOARD_M1_POSITIVE", "BOARD_M2_POSITIVE"):
            self._add_port(pin, PortType.MOTOR_POSITIVE, DigitalState.HI)
            
        for pin in ("BOARD_M1_NEGATIVE", "BOARD_M2_NEGATIVE"):
            self._add_port(pin, PortType.MOTOR_NEGATIVE, DigitalState.LO)
        
    def _add_port(self, name: str, port_type: PortType, state: DigitalState):
        self._ports[name] = Port(name, port_type, state)
    
    def connect(self, start_port: Port, end_port: Port) -> bool:
        print(f"CONNECT: {start_port} -> {end_port}")
        wire = Wire(start_port, end_port)
        if not wire.is_valid:
            return False
        self._wires.append(wire)
        return True
    
    def disconnect(self, start_port: Port, end_port: Port) -> None:
        print(f"DISCONNECT: {start_port} -> {end_port}")
        wire = Wire(start_port, end_port)
        self._wires.remove(wire)
        
    #TODO: update docstrings
    def get_pin_state(self, name: str) -> DigitalState:
        """Getter for the state of any general purpose pin on the Crumble board.
        pin: Pin | Pin whose state to return"""
        return self._ports[name].state

    def set_pin_state(self, name: str, state: DigitalState) -> None:
        """Setter for the state of any general purpose pin on the Crumble board.
        ARGS:
        pin: Pin | Pin whose state to set
        state: DigitalState | State to set the pin into"""
        self._ports[name].state = state

@dataclass
class RuntimeContextClass:
    board: BoardClass
    _variables: dict[str, int] = field(default_factory=dict)
    _motors: dict[MotorNumber, Motor] = field(default_factory=dict)
    _servos: dict[Port, Servo] = field(default_factory=dict)
    _sparkles: dict[int, Sparkle] = field(default_factory=dict)
    
    unwired_components: list[object] = field(default_factory=list)

    def get_variable_value(self, name: str) -> int:
        """Getter that returns the value of any variable as an integer.
        name: str | (Lowercase) Name of the variable"""
        return self._variables[name]

    def set_variable_value(self, name: str, value: int):
        """Setter for any variable in the program, used to set or change variable values."""
        self._variables[name] = value
    
    def get_motor(self, number: MotorNumber) -> Motor:
        return self._motors[number]
    
    def set_motor(self, number: MotorNumber, motor: Motor) -> None:
        self._motors[number] = motor
        
    def get_servo(self, port: Port) -> Servo:
        """Getter for any servo connected to the Crumble board.
        pin: Pin where servo connection is held whose information to return"""
        return self._servos[port]

    def set_servo(self, port: Port, servo: Servo) -> None:
        """Setter for any servo connected to the Crumble board.
        ARGS:
        pin: Pin | Pin where the connection is held
        state: ServoState | Angle to which the servo will be set"""
        self._servos[port] = servo
    
    def resolve_connections(self) -> list[object]:
        board_ports = set(self.board._ports.values())
        connections: dict[Port, Port] = {}
        for wire in self.board._wires:
            if wire.start in board_ports:
                connections[wire.start] = wire.end
            elif wire.end in board_ports:
                connections[wire.end] = wire.start
        
        handlers = {
            Motor: self.register_motor
        }
        
        registered = []
        
        #TODO: see if list() is necessary
        for component in list(self.unwired_components):
            handler = handlers.get(type(component))
            if handler and handler(component, connections):
                self.unwired_components.remove(component)
                registered.append(component)
        
        return registered
    
    def register_motor(self, motor: Motor, connections: dict[Port, Port]) -> bool:
        if not motor.positive_port or not motor.negative_port:
            return False
        
        motor_1_pins = {self.board._ports["BOARD_M1_POSITIVE"], self.board._ports["BOARD_M1_NEGATIVE"]}
        motor_2_pins = {self.board._ports["BOARD_M2_POSITIVE"], self.board._ports["BOARD_M2_NEGATIVE"]}
        
        if {motor.positive_port, motor.negative_port} == motor_1_pins:
            motor.number = MotorNumber.M1
            self._motors[MotorNumber.M1] = motor
            print("A")
            return True
        elif {motor.positive_port, motor.negative_port} == motor_2_pins:
            motor.number = MotorNumber.M2
            self._motors[MotorNumber.M2] = motor
            print("B")
            return True
        
        return False
    
    def unregister_motor(self, motor: Motor) -> bool:
        print(motor.number)
        if not motor.number in self._motors.keys():
            return False

        self._motors.pop(motor.number)

#TODO: See if I should evaluate variable here or earlier
    def get_sparkle(self, address: int | Variable, context: RuntimeContextClass):
        """Getter for any sparkle connected to the Crumble board.
        address: given address to the sparkle, starting at 0"""
        if isinstance(address, Variable):
            return self._sparkles[address.evaluate(context)]
        return self.sparkles[address]

    def set_sparkle(self, address: int | Variable, sparkle: Sparkle, context: RuntimeContextClass):
        """Setter for any sparkle connected to the Crumble board.
        ARGS:
        address: int | Address of the sparkle where the action is to be performed
        rgb: SparkleState | Set of colors for the sparkle to set"""
        if isinstance(address, Variable):
            self.sparkles[address.evaluate(context)] = sparkle
        else:
            self.sparkles[address] = sparkle

@dataclass
class Colour:
    red: InputSocket
    green: InputSocket
    blue: InputSocket

class Node(ABC):
    # required_ports = {
    #     "positive": PortType.POSITIVE,
    #     "negative": PortType.NEGATIVE,
    # }
    pass

@dataclass
class WhenRunBlock(Node):
    x: int = 0
    y: int = 0

class Statement(ABC):
    """Abstract class from where every statement inherits for organization purposes
    STATEMENT: piece of code that performs a hardware action"""
    pass

class IOStatement(Statement): pass

@dataclass
class DigitalOutputBlock(IOStatement):
    port: Port
    def execute(self, context: RuntimeContextClass):
        """Performs the DigitalOutputBlock's action: change the state of a specified pin"""
        context.board.set_pin_state(self.port.name, self.port.state)

@dataclass
class MotorBlock(IOStatement):
    motor_ID: MotorNumber
    action: MotorAction
    speed: InputSocket | None = None
    
    def execute(self, context: RuntimeContextClass):
        """Performs the MotorBlock's action: change the action or speed of a specified motor"""
        motor_old = context.get_motor(self.motor_ID)
        motor_old.set_state(MotorState(
            self.action,
            self.speed.evaluate(context) if self.speed is not None and self.action is not MotorAction.STOP else 0
        ))
        context.set_motor(self.motor_ID, motor_old)
#BREAKPOINT: Check pending on whether stop makes sure no speed is applied

@dataclass
class DigitalInputBlock(Expression):
    port: Port
    digitalstate: DigitalState

    def evaluate(self, context: RuntimeContextClass) -> bool:
        return context.board.get_pin_state(self.port.name) == self.digitalstate

@dataclass
class AnalogueInput(Expression):
    port: Port

    def evaluate(self, context: RuntimeContextClass):
        pass

@dataclass
class ServoBlock(IOStatement):
    port: Port
    angle: InputSocket

    # def _initialize(self, context: RuntimeContextClass):
    #     if self.port not in context._servos.keys():
    #         context.set_servo(self.port, Servo())
    #         context.set_servo_state()
    #         context.board.set_pin_connection(self.pin, Connections.SERVO)

    def execute(self, context: RuntimeContextClass):
        """Performs the ServboBlock's action: control a specified servo, regardless of mode"""
        # self._initialize(context)
        servo_old = context.get_servo(self.port)
        servo_old.set_state(ServoState(self.angle.evaluate(context)))
        context.set_servo(self.port, servo_old)

@dataclass
class ServoBlockType(IOStatement):
    pin: str
    angle: InputSocket
    type: ServoType

    def _initialize(self, context: RuntimeContextClass):
        if self.pin not in context._servos.keys():
            context.set_servo_state(self.pin, ServoState())
            context.board.set_pin_connection(self.pin, Connections.SERVO)

    def execute(self, context: RuntimeContextClass):
        """Performs the ServoBlockType's action: control a specified servo with regard to the mode"""
        self._initialize(context)
        context.set_servo_state(self.pin, ServoState(self.angle.evaluate(context), self.type))

#BREAKPOINT: Find out what turning off a servo actually means
#BREAKPOINT: Once behavior of ServoOffBlock is clarified, determine whether initialization is required
@dataclass
class ServoOffBlock(IOStatement):
    pin: str

    def execute(self, context: RuntimeContextClass):
        """Turns off a specified servo"""
        pass

#BREAKPOINT: GUI: Add a slider that lets change this dinamically
@dataclass
class DistanceBlock(Expression):
    trig: str
    echo: str

    def evaluate(self, context: RuntimeContextClass):
        while True:
            try:
                return int(input("Insert measured distance here as a whole number in cm: "))
            except ValueError:
                print("That seems not to be a whole number! Try again")

class SparkleStatement(Statement): pass

@dataclass
class SetSparkleBlock(SparkleStatement):
    address: InputSocket
    colour: Colour      #They use brit spelling...

    #TODO: change to BoardClass, as motor
    def initialize(self, context: RuntimeContextClass) -> None:
        if self.address.evaluate(context) not in context.sparkles.keys():
            context.set_sparkle_rgb(self.address.evaluate(context), SparkleState(0, 0, 0))
            context.board.set_pin_connection(str.D, Connections.SPARKLE)

    def execute(self, context: RuntimeContextClass) -> None:
        context.set_sparkle_rgb(self.address.evaluate(context), SparkleState(
            self.colour.red.evaluate(context),
            self.colour.green.evaluate(context),
            self.colour.blue.evaluate(context)
            ))

@dataclass
class TurnSparkleOffBlock(SparkleStatement):
    address: InputSocket

    def execute(self, context: RuntimeContextClass) -> None:
        if self.address.evaluate(context) in context.sparkles.keys():
            context.set_sparkle_rgb(self.address.evaluate(context), SparkleState(0, 0, 0))

@dataclass
class SetAllSparklesBlock(SparkleStatement):
    colour: Colour

    def execute(self, context: RuntimeContextClass) -> None:
        for address in context.sparkles:
            context.set_sparkle_rgb(address, SparkleState(
            self.colour.red.evaluate(context),
            self.colour.green.evaluate(context),
            self.colour.blue.evaluate(context)
            ))

#BREAKPOINT: self-closing XML tag!!! Need to find otu how to process those
@dataclass
class TurnAllSparklesOffBlock(SparkleStatement):
    def execute(self, context: RuntimeContextClass) -> None:
        for address in context.sparkles:
            context.set_sparkle_rgb(address, SparkleState(0, 0, 0))

@dataclass
class SetSparkleRGBBlock(SparkleStatement):
    address: InputSocket
    colour: Colour

    #BREAKPOINT: GUI: Make initialization trigger off by sparkle connection
    def initialize(self, context: RuntimeContextClass) -> None:
        if self.address.evaluate(context) not in context.sparkles.keys():
            context.set_sparkle_rgb(self.address.evaluate(context), SparkleState(0, 0, 0))
            context.board.set_pin_connection(str.D, Connections.SPARKLE)

    def execute(self, context: RuntimeContextClass) -> None:
        self.initialize(context)
        context.set_sparkle_rgb(self.address.evaluate(context), SparkleState(
            self.colour.red.evaluate(context),
            self.colour.green.evaluate(context),
            self.colour.blue.evaluate(context)
            ))

@dataclass
class SetAllSparklesRGBBlock(SparkleStatement):
    colour: Colour

    def execute(self, context: RuntimeContextClass) -> None:
        for address in context.sparkles:
            context.set_sparkle_rgb(address, SparkleState(
            self.colour.red.evaluate(context),
            self.colour.green.evaluate(context),
            self.colour.blue.evaluate(context)
            ))

@dataclass
class SetSparkleBatonBlock(SparkleStatement):
    def execute(self):
        raise NotImplementedError

@dataclass
class SetSparkleMatrixBlock(SparkleStatement):
    def execute(self):
        raise NotImplementedError

#BREAKPOINT: determine whether I should make these inherit from ABC too
class ControlStatement(Statement): pass

#BREAKPOINT: Fix the busy wait!!
#BREAKPOINT: Researhc time.sleep() behavior, if it only stops active module, see if I could reuse it here instead of
# monotonic()
@dataclass
class WaitBlock(ControlStatement):
    time: InputSocket

    def execute(self, context: RuntimeContextClass) -> None:
        deadline = monotonic() + self.time.evaluate(context)
        while True:
            if deadline <= monotonic():
                break

#BREAKPOINT: Division may return float: investigate, and if so, change
@dataclass
class WaitMSBlock(ControlStatement):
    time: InputSocket

    def execute(self, context: RuntimeContextClass) -> None:
        deadline = monotonic() + (self.time.evaluate(context) / 1000)
        while True:
            if deadline <= monotonic():
                break

@dataclass
class WaitUntilBlock(ControlStatement):
    conditional: Expression

    def execute(self, context: RuntimeContextClass):
        while True:
            if self.conditional.evaluate(context) == True:
                break

@dataclass
class IfBlock(ControlStatement):
    pass

@dataclass
class IfElseBlock(ControlStatement):
    pass

@dataclass
class DoUntilBlock(ControlStatement):
    pass

@dataclass
class DoForeverBlock(ControlStatement):
    pass

@dataclass
class DoTimesBlock(ControlStatement):
    pass

@dataclass
class BooleanExpression(Expression): pass

#BREAKPOINT: make all Booleans dataclasses
@dataclass
class EqualityExpression(BooleanExpression):
    larg: InputSocket            #Larg -> Left Argument, that's actually pretty neat
    rarg: InputSocket

    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) == self.rarg.evaluate(context)

@dataclass
class InequalityExpression(BooleanExpression):
    larg: InputSocket
    rarg: InputSocket

    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) != self.rarg.evaluate(context)

#BREAKPOINT: For now treating as '>', check if could be '>='
@dataclass
class GreaterThanExpression(BooleanExpression):
    larg: InputSocket
    rarg: InputSocket

    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) > self.rarg.evaluate(context)

#BREAKPOINT: For now treating as '<', check if could be '<='
@dataclass
class FewerThanExpression(BooleanExpression):
    larg: InputSocket
    rarg: InputSocket

    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) < self.rarg.evaluate(context)

@dataclass
class AndExpression(BooleanExpression):
    larg: InputSocket
    rarg: InputSocket

    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) and self.rarg.evaluate(context)

@dataclass
class OrExpression(BooleanExpression):
    larg: InputSocket
    rarg: InputSocket

    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) or self.rarg.evaluate(context)

@dataclass
class NotExpression(BooleanExpression):
    rarg: InputSocket       #I see someone at Crumble decided rarg was better than larg or simply arg...

    def evaluate(self, context: RuntimeContextClass):
        return not self.rarg.evaluate(context)

@dataclass
class MathematicalExpression(Expression, ABC):
    larg: InputSocket
    rarg: InputSocket

#BREAKPOINT: See if I need supper or not
#BREAKPOINT: Crumble handles values as 16-bit signed integer (-32,768 -- 32,767), add integer overflows for that
@dataclass
class AddBlock(MathematicalExpression):
    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) + self.rarg.evaluate(context)

@dataclass
class SubtractionMathematicalExpression(MathematicalExpression):
    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) - self.rarg.evaluate(context)

@dataclass
class MultiplicationMathematicalExpression(MathematicalExpression):
    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) * self.rarg.evaluate(context)

@dataclass
class DivisionMathematicalExpression(MathematicalExpression):
    def evaluate(self, context: RuntimeContextClass):
        return self.larg.evaluate(context) / self.rarg.evaluate(context)

@dataclass
class Random(Expression):
    min: InputSocket
    max: InputSocket

    def evaluate(self, context: RuntimeContextClass):
        return randint(self.min.evaluate(context), self.max.evaluate(context))

def runtime_init() -> RuntimeContextClass:
    return RuntimeContextClass(BoardClass())

if __name__ == "__main__":
    runtime_context = runtime_init()