# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

import emulator.file_process as fp
import emulator.objects as objects
#from objects import runtime_init, Statement
import logging
from miscellaneous.paths import LOGS_FILE

#TODO: See if I can make filename = pt.LOGS_FILE, works fine otherwise
logger = logging.getLogger("[EMULATOR_MAIN]")
logging.basicConfig(filename=LOGS_FILE, encoding='UTF-8', level=logging.DEBUG, format='[%(levelname)s] %(name)s @ %(asctime)s: %(message)s')
#global paths_module

#BREAKPOINT: Pending test for all Crumble blocks
def run_program(program: objects.Program, runtime_context: objects.RuntimeContextClass):
    statement = 0 
    for statement in range(0, len(program.statements)):
        current = program.statements[statement]
        if isinstance(current, objects.Statement):
            current.execute(runtime_context)
        else:
            current.evaluate(runtime_context)
        statement += 1
        
#BREAKPOINT: Globals are temporary fixes
def main(file_path, runtime_context: objects.RuntimeContextClass):
    fp.main(file_path, runtime_context)
    program = fp.program
    run_program(program, runtime_context)

def instantiate():
    logger.debug("RuntimeContextClass now instantiating... ")   #Check spelling's right for that last one
    return(objects.runtime_init())  #Runtime context, program
    
if __name__ == "__main__":
    main()