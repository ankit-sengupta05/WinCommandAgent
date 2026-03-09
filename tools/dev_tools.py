import subprocess

def run_python_file(path: str):
    subprocess.run(["python", path])

TOOLS = {
    "run_python_file": run_python_file
}