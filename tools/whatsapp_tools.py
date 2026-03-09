import pyautogui
import time
import os
import pygetwindow as gw
import pyperclip

pyautogui.FAILSAFE = True

# -----------------------------
# IMAGE ASSET PATHS
# -----------------------------
PLUS_BUTTON_IMG = r"C:\Users\ankit\Projects\Windows\WindowsAgent\assets\prerequsit\whatsapp\plus_button.png"
DOCUMENT_ICON_IMG = r"C:\Users\ankit\Projects\Windows\WindowsAgent\assets\prerequsit\whatsapp\document_icon.png"
PHOTO_VIDEO_ICON_IMG = r"C:\Users\ankit\Projects\Windows\WindowsAgent\assets\prerequsit\whatsapp\photo_video.png"

# -----------------------------
# UTILITY
# -----------------------------
def wait(seconds=1.0):
    time.sleep(seconds)

def paste_text(text):
    """Unicode-safe paste using clipboard"""
    pyperclip.copy(text)
    wait(0.2)
    pyautogui.hotkey("ctrl", "v")
    wait(0.2)

def bring_whatsapp_to_front():
    windows = gw.getWindowsWithTitle("WhatsApp")
    if windows:
        win = windows[0]
        if not win.isActive:
            win.activate()
            wait(1)
        print("[Agent] WhatsApp focused")
        return True
    else:
        print("[Agent] WhatsApp not running → opening")
        open_whatsapp()
        return True

def robust_click(image_path, timeout=10):
    print(f"[Agent] Searching for {image_path}")
    start = time.time()

    while time.time() - start < timeout:
        for confidence in [0.85, 0.8, 0.75, 0.7, 0.65]:
            try:
                loc = pyautogui.locateOnScreen(
                    image_path,
                    confidence=confidence,
                    grayscale=True
                )
            except Exception:
                print("[Agent] OpenCV required → pip install opencv-python")
                return False

            if loc:
                pyautogui.click(pyautogui.center(loc))
                print(f"[Agent] Clicked {image_path}")
                return True

        time.sleep(0.5)

    print(f"[Agent] Failed to find {image_path}")
    return False

def wait_for_file_dialog(timeout=10):
    print("[Agent] Waiting for file dialog...")
    start = time.time()

    while time.time() - start < timeout:
        for title in ["Open", "Choose File", "Select file"]:
            windows = gw.getWindowsWithTitle(title)
            if windows:
                dialog = windows[0]
                dialog.activate()
                wait(1)
                print("[Agent] File dialog focused")
                return True
        time.sleep(0.5)

    print("[Agent] File dialog not detected")
    return False

# -----------------------------
# WHATSAPP CORE
# -----------------------------
def open_whatsapp():
    print("[Agent] Opening WhatsApp")
    pyautogui.press('win')
    wait(1)
    pyautogui.write("WhatsApp")
    wait(1)
    pyautogui.press('enter')
    wait(8)

def focus_contact(contact: str):
    print(f"[Agent] Selecting contact: {contact}")
    bring_whatsapp_to_front()

    pyautogui.hotkey('ctrl', 'f')
    wait(1)

    paste_text(contact)

    pyautogui.press('enter')
    wait(2)

def send_whatsapp_message(contact: str, message: str):
    focus_contact(contact)

    paste_text(message)
    wait(0.5)
    pyautogui.press('enter')

    print(f"[WhatsApp Tool] Message sent to {contact}")

# -----------------------------
# SMART FILE SENDING
# -----------------------------
def send_whatsapp_file(contact: str, file_path: str, caption: str = None):
    print("[WhatsApp Tool] Preparing to send file")

    if not os.path.exists(file_path):
        print("[WhatsApp Tool] File not found:", file_path)
        return

    file_path = os.path.abspath(file_path)

    directory = os.path.dirname(file_path)
    filename = os.path.basename(file_path)

    if not directory.endswith("\\"):
        directory += "\\"

    # -----------------------------
    # SMART FILE TYPE DETECTION
    # -----------------------------
    image_video_ext = [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp",
        ".mp4", ".mov", ".avi", ".mkv"
    ]

    ext = os.path.splitext(filename)[1].lower()

    if ext in image_video_ext:
        attachment_type = "photo_video"
    else:
        attachment_type = "document"

    print(f"[WhatsApp Tool] Detected type: {attachment_type}")

    # Focus contact
    focus_contact(contact)

    # Click +
    if not robust_click(PLUS_BUTTON_IMG):
        return

    wait(1)

    # Smart icon selection
    if attachment_type == "photo_video":
        if not robust_click(PHOTO_VIDEO_ICON_IMG):
            print("[Fallback] Trying Document")
            if not robust_click(DOCUMENT_ICON_IMG):
                return
    else:
        if not robust_click(DOCUMENT_ICON_IMG):
            print("[Fallback] Trying Photo/Video")
            if not robust_click(PHOTO_VIDEO_ICON_IMG):
                return

    # Wait for file dialog
    if not wait_for_file_dialog():
        return

    # Navigate to folder
    pyautogui.hotkey("ctrl", "l")
    wait(0.5)
    paste_text(directory)
    pyautogui.press("enter")
    wait(2)

    # Focus filename box
    pyautogui.hotkey("alt", "n")
    wait(0.5)
    pyautogui.hotkey("ctrl", "a")
    wait(0.2)
    paste_text(filename)
    wait(0.5)
    pyautogui.press("enter")

    # Wait for preview (important for images/videos)
    wait(3)

    # Optional caption
    if caption:
        print("[WhatsApp Tool] Adding caption")
        wait(1)
        paste_text(caption)
        wait(0.5)

    # Final send
    pyautogui.press("enter")
    wait(1)

    print(f"[WhatsApp Tool] File sent to {contact}")

# -----------------------------
# TOOL REGISTRY
# -----------------------------
TOOLS = {
    "open_whatsapp": open_whatsapp,
    "send_whatsapp_message": send_whatsapp_message,
    "send_whatsapp_file": send_whatsapp_file
}

# -----------------------------
# SIMPLE AGENT LOOP
# -----------------------------
if __name__ == "__main__":
    print("\n[Agent] WhatsApp Automation Ready")
    print('Example 1: Send file "C:\\test.pdf" to John')
    print('Example 2: Send file "C:\\image.png" "Here is the image" to John')
    print('Example 3: Send message "Hello" to John')
    print("Type 'exit' to quit\n")

    while True:
        instruction = input("Instruction: ")

        if instruction.lower() == "exit":
            break

        try:
            if instruction.lower().startswith("send file"):
                parts = instruction.split('"')
                file_path = parts[1]

                # Caption optional
                if len(parts) >= 4:
                    caption = parts[3]
                else:
                    caption = None

                contact = instruction.split("to ")[1].strip()
                send_whatsapp_file(contact, file_path, caption)

            elif instruction.lower().startswith("send message"):
                parts = instruction.split('"')
                message = parts[1]
                contact = instruction.split("to ")[1].strip()
                send_whatsapp_message(contact, message)

            else:
                print("[Agent] Instruction not recognized")

        except Exception as e:
            print("[Agent] Error:", e)