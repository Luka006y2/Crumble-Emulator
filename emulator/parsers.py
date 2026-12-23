# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

import emulator.objects as objects

#BREAKPOINT: Find out how version and language are relevant
def program_parser(root) -> objects.Program:
    """Parses the first few lines of a Crumble code, including the language and version.
    root: Root"""
    language = root.attrib.get("language")
    version = root.attrib.get("version")
    return objects.Program(language=language, version=version)

#BREAKPOINT: pending
def variable(element, runtime_context: objects.RuntimeContextClass):
    name = element.text
    #object = objects.Variable(name, 0)
    runtime_context.set_variable_value(name, 0)
    return object

def none(element, program):
    pass

def get_adopted_block(block, index=0):
    point = block.find(f"./adopt_point[@index='{index}']")

    if point is None:
        return None

    return next(iter(point), None)

def InputSocket(element):
    default_value = int(float(element.text))   #BREAKPOINT: Check this int() works fine
    connected_expression = get_adopted_block(element) # if get_adopted_block(element) is not None else None
    return objects.InputSocket(
        default_value = int(float(default_value)),
        connected_expression = connected_expression
    )
    
#TODO: Consider if I actually need all functions to return their blocks or simply append them
def WhenRun(element, program: objects.Program) -> objects.WhenRunBlock:
    x = element.find("x").text
    y = element.find("y").text
    object = objects.WhenRunBlock(x, y)
    return object

#TODO: After pin refactoring I need to refactor ALL parsers... -sobs-
def DigitalOutput(element, program: objects.Program) -> objects.DigitalOutputBlock:
    port = objects.Port(
        element.find("pin").text,
        objects.PortType.GENERAL_PIN,
        objects.DigitalState(1 if element.find("state").text == "HI" else 0)
        )
    object = objects.DigitalOutputBlock(
        port = port,
    )
    program.statements.append(object)
    return object

def MotorBlock(element, program: objects.Program) -> objects.MotorBlock:
    motor = objects.MotorNumber(int(element.find("motor").text))
    action = objects.MotorAction(element.find("action").text)
    speed = InputSocket(element.find("speed"))
    
    object = objects.MotorBlock(
        motor_ID = motor,
        action = action,
        speed = speed
    )
    program.statements.append(object)
    return object

#TODO: Should maybe change 'program' for the object where the block is inserted
def DigitalInput(element, program: objects.Program) -> objects.DigitalInputBlock:
    pin = objects.Pin(element.find("pin").text)
    state = objects.DigitalState(element.find("state").text)
    object = objects.DigitalInputBlock(
        pin = pin,
        digitalstate = state
    )
    return object

def AnalogueInput(element, program: objects.Program) -> objects.AnalogueInput:
    pin = objects.Pin(element.find("pin").text)
    object = objects.AnalogueInput(
        pin = pin
    )
    return object

def Servo(element, program: objects.Program) -> objects.ServoBlock:
    pin = objects.Pin(element.find("pin").text)
    angle = InputSocket(element.find("angle"))
    object = objects.ServoBlock(
        pin = pin,
        angle = angle
    )
    program.statements.append(object)
    return object

#BREAKPOINT: Check this one works fine later
def ServoType(element, program: objects.Program) -> objects.ServoBlockType:
    pin = objects.Pin(element.find("pin").text)
    angle = InputSocket(element.find("angle"))
    type = objects.ServoType(element.find("type").text)
    object = objects.ServoBlockType(
        pin = pin,
        angle = angle,
        type = type
    )
    program.statements.append(object)
    return object

def ServoOff(element, program: objects.Program) -> objects.ServoOffBlock:
    pin = objects.Pin(element.find("pin").text)
    object = objects.ServoOffBlock(
        pin = pin
    )
    program.statements.append(object)
    return object

def Distance(element, program: objects.Program) -> objects.DistanceBlock:
    trig = objects.Pin(element.find("trig").text)
    echo = objects.Pin(element.find("echo").text)
    object = objects.DistanceBlock(
        trig = trig,
        echo = echo
    )
    return object

#BREAKPOINT: link to SetSparkleRGB too
def SetSparkle(element, program: objects.Program) -> objects.SetSparkleBlock:
    address = InputSocket(element.find("address"))
    colour = objects.Colour(
        InputSocket(element.find(".//red")),
        InputSocket(element.find(".//green")),
        InputSocket(element.find(".//blue"))
    )
    object = objects.SetSparkleBlock(address, colour)
    program.statements.append(object)
    return object

def TurnSparkleOff(element, program: objects.Program) -> objects.TurnSparkleOffBlock:
    address = InputSocket(element.find("address"))
    object = objects.TurnSparkleOffBlock(address)
    program.statements.append(object)
    return object

#BREAKPOINT: link to SetAllSparklesRGBBlock too
def SetAllSparkles(element, program: objects.Program) -> objects.SetAllSparklesBlock:
    colour = objects.Colour(
        InputSocket(element.find(".//red")),
        InputSocket(element.find(".//green")),
        InputSocket(element.find(".//blue"))
    )
    object = objects.SetAllSparklesBlock(colour)
    program.statements.append(object)
    return object

def TurnAllSparklesOff(element, program: objects.Program) -> objects.TurnAllSparklesOffBlock:
    object = objects.TurnAllSparklesOffBlock()
    program.statements.append(object)
    return object

def Wait(element, program: objects.Program) -> objects.WaitBlock:
    time = InputSocket(element.find("time"))
    object = objects.WaitBlock(time)
    program.statements.append(object)
    return object

def WaitMS(element, program: objects.Program) -> objects.WaitMSBlock:
    time = InputSocket(element.find("time"))
    object = objects.WaitMSBlock(time)
    program.statements.append(object)
    return object

def WaitUntil(element, program: objects.Program) -> objects.WaitUntilBlock:
    conditional = get_adopted_block(element)




def Add(element, program: objects.Program) -> objects.AddBlock:
    larg = InputSocket(element.find("larg"))
    rarg = InputSocket(element.find("rarg"))
    object = objects.AddBlock(larg, rarg)
    return object