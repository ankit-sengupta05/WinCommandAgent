import subprocess
import pyautogui
import time
import os

def open_app_start_menu(app_name: str):
    pyautogui.press("win")
    time.sleep(1)
    pyautogui.write(app_name)
    time.sleep(1)
    pyautogui.press("enter")
    time.sleep(5)

def type_text(text: str, interval=0.05):
    pyautogui.write(text, interval=interval)

def press_key(key: str):
    pyautogui.press(key)

def hotkey(*args):
    pyautogui.hotkey(*args)

TOOLS = {
    "open_app_start_menu": open_app_start_menu,
    "type_text": type_text,
    "press_key": press_key,
    "hotkey": hotkey
}