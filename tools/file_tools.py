import os

def create_file(path: str, content: str = ""):
    with open(path, "w") as f:
        f.write(content)

def read_file(path: str):
    with open(path, "r") as f:
        return f.read()

TOOLS = {
    "create_file": create_file,
    "read_file": read_file
}