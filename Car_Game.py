#QUESTION
#Build a simple car game with commands like 'start', 'stop', 'help', 'quit'. 
#'start' print the statement that car has started, 'stop' print the statement that the car has stopped, 'quit' just quits the game
#'help' displays all the car commands
#NOTE: The should accept one type of command at a time, if the command is 'start' and again the user enters 'start' a mad message or a statement of your own should display

instr2 = ""
while True:
    instr = input("> ").lower()
    if instr == 'help':
        if instr2 == instr:
            print("The instructions are given above")
        else:
            instr2='help'
            print("start - to start the car\nstop - to stop the car\nquit - to exit")
    elif instr == 'start':
        if instr2 == instr:
            print("The car is already started. It won't go to the moon if u press start again")
        else:
            instr2 = 'start'
            print("Car started... Ready to go")
    elif instr == 'stop':
        if instr2 == instr:
            print("The car is already stopped. It won't get inside ur pocket if u press stop again")
        else:
            instr2='stop'
            print("Car stopped")
    elif instr == 'quit':
        break
    else:
        print("I don't understand that")
