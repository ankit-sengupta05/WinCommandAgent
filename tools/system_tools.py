import subprocess
import pyautogui
import time

def open_notepad():
    subprocess.Popen("notepad.exe")
    time.sleep(1.5)

def type_text(text: str):
    pyautogui.write(text, interval=0.05)

def save_as(filename: str):
    pyautogui.hotkey('ctrl', 's')
    time.sleep(1)
    pyautogui.write(filename)
    pyautogui.press('enter')
    time.sleep(0.5)

TOOLS = {
    "open_notepad": open_notepad,
    "type_text": type_text,
    "save_as": save_as
}