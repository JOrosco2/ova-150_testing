import re

#Remove any illegal file/folder characters from the user provided input
def sanitize_input(name:str):
        #Replace spaces with underscores
        name = name.replace(" ","_")
        #Remove illegal characters:
        name = re.sub(r'[\\/:*?"<>|]', "", name)
        return name