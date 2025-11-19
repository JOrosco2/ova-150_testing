from utils.logger import TestSession
from utils.io_helper import sanitize_input

class MainMenu:
    def __init__(self,session: TestSession):
        self.session = session

    def show(self):
        self.session.logger.debug("Displaying main menu.")
        print("****************************************")
        print("*********OVA 150 Test Main Menu*********")
        print("****************************************")
        print("Please make a selection:")
        print("1. Attenuator Sweep")
        print("2. Update Session Name")
        print("3. Exit")

        choice = input("Enter selection: ").strip()

        while choice not in ["1","2","3"]:

            choice = input("Invalid entry! Please make a valid selection: ")

        return int(choice)

#Prompt the user to input a name for the session
def get_session_name():
    session_name = input(f"Please enter a name for this session: ")
    #remove any illegal characters from the file name
    session_name = sanitize_input(session_name)
    
    return session_name
    