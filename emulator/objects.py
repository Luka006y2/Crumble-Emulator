from abc import ABC
from enum import Enum, auto
from dataclasses import dataclass, field
from time import monotonic
from random import randint

class BlockProcessingError(Exception): pass

#Should actually be Logic_Pin, but I realized too late when all the code was already using it
class Pin(Enum):
    """General purpose pins available in the Crumble board
    Pin: A | B | C | D"""
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    #TEST
    # DIGITAL = auto()
    # BOARD_POSITIVE = auto()
    # BOARD_NEGATIVE = auto()
    # MOTOR_POSITIVE = auto()
    # MOTOR_NEGATIVE = auto()
    # MOTOR = auto()
    # SERVO = auto()
    # SPARKLE = auto()

class PortType(Enum):
    NONE = auto()
    DIGITAL = auto()
    BOARD_POSITIVE_TOP = auto()
    BOARD_POSITIVE_DOWN = auto()
    BOARD_NEGATIVE_TOP = auto()
    BOARD_NEGATIVE_DOWN = auto()
    BOARD_M1_POSITIVE = auto()
    BOARD_M1_NEGATIVE = auto()
    BOARD_M2_POSITIVE = auto()
    BOARD_M2_NEGATIVE = auto()
    MOTOR_POSITIVE = auto()
    MOTOR_NEGATIVE = auto()
    MOTOR = auto()
    SERVO = auto()
    SPARKLE = auto()

class DigitalState(Enum):
    """Digital states available for pins in the Crumble board resembling binary states
    State: HI (1) | LO (0)"""
    HI = "HI"
    LO = "LO"

class MotorNumber(Enum):
    """Motors pins available in the Crumble board
    Motor Number: M1 | M2"""
    M1 = 1
    M2 = 2
    
class MotorAction(Enum):
    """Actions availble for motors in the Crumble board
    Action: FORWARD | REVERSE | STOP"""
    FORWARD = "FORWARD"
    REVERSE = "REVERSE"
    STOP = "STOP"
    
class Connections(Enum):
    """Digital components supported by the program for connection via general purpose pins."""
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
    _pins: dict[Pin, DigitalState] = field(
        default_factory=lambda: { pin: DigitalState.LO for pin in Pin }
    )
    _pin_connections: dict[Pin, Connections] = field(
        default_factory=lambda: { pin: Connections.NONE for pin in Pin }
    )
    _motors: dict[MotorNumber, MotorState] = field(
        default_factory=lambda: { motor: MotorState() for motor in MotorNumber }
    )
    def get_pin_state(self, pin: Pin | PortType) -> DigitalState:
        """Getter for the state of any general purpose pin on the Crumble board.
        pin: Pin | Pin whose state to return"""
        return self._pins[pin]
    
    def set_pin_state(self, pin: Pin | PortType, state: DigitalState) -> None:
        """Setter for the state of any general purpose pin on the Crumble board.
        ARGS:
        pin: Pin | Pin whose state to set
        state: DigitalState | State to set the pin into"""
        self._pins[pin] = state
    
    def get_pin_connection(self, pin: Pin | PortType) -> Connections:
        """Getter for the connected device to any general purpose pin on the Crumble board.
        pin: Pin | Pin whose state to return"""
        return self._pin_connections[pin]
    
    #BREAKPOINT: was previously "set_pin_connection", check nothing broke after change
    def set_port_connection(self, pin: Pin | PortType, connection: Connections | PortType) -> None:
        """Setter for the connected device to any general purpose pin on the Crumble board.
        ARGS:
        pin: Pin | Pin whose active connection to change
        connection: Connections | Connection to set the pin to"""
        self._pin_connections[pin] = connection

    def set_motor_state(self, motor: MotorNumber, state: MotorState) -> None:
        """Setter for the action and speed of any motor on the Crumble board
        ARGS:
        motor: MotorNumber | Motor whose state to set
        state: MotorState | Action and speed to set the motor to"""
        self._motors[motor] = state

#TODO: Test these two new methods work fine.
    def check_valid_connection(self, pin: Pin | PortType) -> bool:
        connection = self.get_pin_connection(pin)
        if isinstance(pin, Pin):
            if connection not in Connections:
                return False
        elif isinstance(pin, PortType):
            if connection in Connections:
                return False
        else:
            return True
    
    def check_valid_connections(self) -> bool:
        for pin in self._pins:
            connection = self.get_pin_connection(pin)
            if isinstance(pin, Pin):
                if connection not in Connections:
                    return False
            elif isinstance(pin, PortType):
                if connection in Connections:
                    return False
            else:
                return True
        

@dataclass
class RuntimeContextClass:
    board: BoardClass
    _variables: dict[str, int] = field(default_factory=dict)
    _servos: dict[Pin, ServoState] = field(default_factory=dict)
    sparkles: dict[int | Variable, SparkleState] = field(default_factory=dict)
    
    def get_variable_value(self, name: str) -> int:
        """Getter that returns the value of any variable as an integer.
        name: str | (Lowercase) Name of the variable"""
        return self._variables[name]
    
    def set_variable_value(self, name: str, value: int):
        """Setter for any variable in the program, used to set or change variable values."""
        self._variables[name] = value
    
    def get_servo_state(self, pin: Pin) -> ServoState:
        """Getter for any servo connected to the Crumble board.
        pin: Pin where servo connection is held whose information to return"""
        return self._servos[pin]
    
    def set_servo_state(self, pin: Pin, state: ServoState) -> None:
        """Setter for any servo connected to the Crumble board.
        ARGS:
        pin: Pin | Pin where the connection is held
        state: ServoState | Angle to which the servo will be set"""
        self._servos[pin] = state
    
    def get_sparkle_rgb(self, address: int):
        """Getter for any sparkle connected to the Crumble board.
        address: given address to the sparkle, starting at 0"""
        return self.sparkles[address]
    
    def set_sparkle_rgb(self, address: int, rgb: SparkleState):
        """Setter for any sparkle connected to the Crumble board.
        ARGS:
        address: int | Address of the sparkle where the action is to be performed
        rgb: SparkleState | Set of colors for the sparkle to set"""
        self.sparkles[address] = rgb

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
    pin: Pin
    digitalstate: DigitalState
    def execute(self, context: RuntimeContextClass):
        """Performs the DigitalOutputBlock's action: change the state of a specified pin"""
        context.board.set_pin_state(self.pin, self.digitalstate)

@dataclass
class MotorBlock(IOStatement):
    motor_ID: MotorNumber
    action: MotorAction
    speed: InputSocket | None = None
    def execute(self, context: RuntimeContextClass):
        """Performs the MotorBlock's action: change the action or speed of a specified motor"""
        context.board.set_motor_state(self.motor_ID, MotorState(
            self.action,
            self.speed.evaluate(context) if self.speed is not None and self.action is not MotorAction.STOP else 0
            ))
#BREAKPOINT: Check pending on whether stop makes sure no speed is applied

@dataclass
class DigitalInputBlock(Expression):
    pin: Pin
    digitalstate: DigitalState
    
    def evaluate(self, context: RuntimeContextClass) -> bool:
        return context.board.get_pin_state(self.pin) == self.digitalstate

@dataclass
class AnalogueInput(Expression):
    pin: Pin
    
    def evaluate(self, context: RuntimeContextClass):
        pass

@dataclass
class ServoBlock(IOStatement):
    pin: Pin
    angle: InputSocket
    
    def _initialize(self, context: RuntimeContextClass):
        if self.pin not in context._servos.keys():
            context.set_servo_state(self.pin, ServoState())
            context.board.set_pin_connection(self.pin, Connections.SERVO)
        
    def execute(self, context: RuntimeContextClass):
        """Performs the ServboBlock's action: control a specified servo, regardless of mode"""
        self._initialize(context)
        context.set_servo_state(self.pin, ServoState(self.angle.evaluate(context)))

@dataclass
class ServoBlockType(IOStatement):
    pin: Pin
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
    pin: Pin
    
    def execute(self, context: RuntimeContextClass):
        """Turns off a specified servo"""
        pass

#BREAKPOINT: GUI: Add a slider that lets change this dinamically
@dataclass
class DistanceBlock(Expression):
    trig: Pin
    echo: Pin
    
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
    
    #BREAKPOINT: GUI: Make initialization trigger off by sparkle connection
    def initialize(self, context: RuntimeContextClass) -> None:
        if self.address.evaluate(context) not in context.sparkles.keys():
            context.set_sparkle_rgb(self.address.evaluate(context), SparkleState(0, 0, 0))
            context.board.set_pin_connection(Pin.D, Connections.SPARKLE)

    def execute(self, context: RuntimeContextClass) -> None:
        self.initialize(context)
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
            context.board.set_pin_connection(Pin.D, Connections.SPARKLE)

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