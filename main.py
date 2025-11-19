from utils.logger import start_session
from user_io.ova_150_test_cli import MainMenu, get_session_name
from process.attenuator_sweep import AttenuatorSweep

def main():
    #Prompt the user for a session name
    session_name = get_session_name()

    #Create the session
    session = start_session("ova_150",session_name)

    #Setup and show the main menu
    menu = MainMenu(session)

    #Run until the user elects to quit
    while True:
        selected_process = menu.show()

        if selected_process == 1:
            #session = connect_instruments(session)
            process = AttenuatorSweep(session)
            process.run
        if selected_process == 2:
            session_name = get_session_name()
            session = start_session("ova_150",session_name)
        if selected_process == 3:
            break
    
    session.logger.info(f"OVA-150 Test Application Complete!")

if __name__ == "__main__":
    main()