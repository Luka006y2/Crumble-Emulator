#import emulator.file_select as fs
import emulator.file_process as fp
import emulator.objects as objects
#from objects import runtime_init, Statement
import logging

#TODO: See if I can make filename = pt.LOGS_FILE, works fine otherwise
logger = logging.getLogger("[EMULATOR_MAIN]")
logging.basicConfig(filename="logs.log", encoding='UTF-8', level=logging.DEBUG, format='[%(levelname)s] %(name)s @ %(asctime)s: %(message)s')
#global paths_module

#BREAKPOINT: Pending test for all Crumble blocks
def run_program(program: objects.Program, runtime_context: objects.RuntimeContextClass):
    statement = 0 
    for statement in range(0, len(program.statements)):
        print(statement)
        current = program.statements[statement]
        print(current)
        if isinstance(current, objects.Statement):
            current.execute(runtime_context)
        else:
            current.evaluate(runtime_context)
        statement += 1
        
#BREAKPOINT: Globals are temporary fixes
def main(file_path):
    fp.main(file_path)
    #global runtime_context
    runtime_context = objects.runtime_init()
    #global program
    program = fp.program
    run_program(program, runtime_context)

def instantiate():
    logger.debug("RuntimeContextClass now instantiating... ")   #Check spelling's right for that last one
    return(objects.runtime_init())  #Runtime context, program
    
if __name__ == "__main__":
    main()