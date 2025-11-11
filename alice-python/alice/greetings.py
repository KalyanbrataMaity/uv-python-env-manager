from rich import print
from rich.text import Text 

def hello(name: str):
    print("Hello, ", Text(name, "bold red"), "!:hugging_face:", sep="")

def goodbye(name: str):
    print("Goodbye, ", Text(name, "italic blue"), "!:wave:", sep="")