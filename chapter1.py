# import pyttsx3
# engine=pyttsx3.init()
# engine.say("Hello world")
# engine.runAndWait()
import os

# Specify the directory (use "." for the current directory)
directory = "."

# List and print the contents
try:
    contents = os.listdir(directory)
    print("Contents of the directory:", directory)
    for item in contents:
        print(item)
except FileNotFoundError:
    print("The specified directory does not exist.")
except PermissionError:
    print("Permission denied to access the directory.")
