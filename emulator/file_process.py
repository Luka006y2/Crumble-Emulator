# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

import xml.etree.ElementTree as ET
import emulator.parsers as parsers
from emulator.objects import BlockProcessingError

Parsers = {
    "Canvas": parsers.none,
    "CrumbleDocument": parsers.program_parser,
    "WhenRunBlock": parsers.WhenRun,
    "DigitalOutputBlock": parsers.DigitalOutput,    #BREAKPOINT: Check if parameters are needed here or not
    "MotorBlock": parsers.MotorBlock,
    "DigitalInputBlock": parsers.DigitalInput,      #See similarity with Add given you can't find as block
    "AnalogueInput": parsers.AnalogueInput,         #Same with previous one
    "ServoBlock": parsers.Servo,
    #"ServoBlockType": parsers.ServoType,       #Not actually working, fix needed
    "ServoOffBlock": parsers.ServoOff,
    "DistanceBlock": parsers.Distance,              #Same
    "SetSprakleBlock": parsers.SetSparkle, #Crumble, mind explaining "Sprakle"?
    "SetSprakleRGBBlock": parsers.SetSparkle,
    "TurnSprakleOffBlock": parsers.TurnSparkleOff,
    "SetAllSpraklesBlock": parsers.SetAllSparkles,
    "SetAllSparklesRGBBlock": parsers.SetAllSparkles,   #Oh so now it is indeed "Sparkles"?
    "TurnAllSpraklesOffBlock": parsers.TurnAllSparklesOff,
    "WaitBlock": parsers.Wait,
    "WaitMSBlock": parsers.WaitMS,
    
    
    "AddBlock": parsers.Add,
    #^ Even though you won't find it as a block, here in case I need it... -09/09/26
}
#BREAKPOINT: Añadir todos los blockes ya creados y listos para parsear del módulo 'parsers'

#TODO: check if better alternative than to use global
def main(file_path, runtime_context):
    with open(file_path,encoding="UTF-8") as archivo:
        tree = ET.parse(archivo)
        root = tree.getroot()
        global program
        program = parsers.program_parser(root)

    def get_attached_block(block, index=0):
        point = block.find(f"./attach_point[@index='{index}']")

        if point is None:
            return None

        return next(iter(point), None)

#TODO: Find out what happens if two variables hold the same name
    def var_walk(element):
        for var in element:
            parsers.variable(var, runtime_context)

    def canvas_walk(element):
        if element.tag == "Canvas":
            next_block = element[0]
        elif element.tag in Parsers:
            Parsers[element.tag](element, program)
            next_block = get_attached_block(element)
        else:
            raise BlockProcessingError(f"Unsupported block: {element.tag}")
        if next_block is not None:
            canvas_walk(next_block)

    Walkers = {
        "Variables": var_walk,
        "Canvas": canvas_walk
    }
    
    def program_walk(element = root):
        if element.tag in Parsers:
            Parsers[element.tag]
        else:
            raise BlockProcessingError(f"Unsupported block: {element.tag}")
        for child in element:
            Walkers[child.tag](child)
    
    program_walk()

if __name__ == "__main__":
    main("C:/Users/Usuario/Downloads/block_master_list.crm")