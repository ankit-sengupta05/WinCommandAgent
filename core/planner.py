import re
from core.llm_engine import LLMEngine

class Planner:
    def __init__(self, llm_engine: LLMEngine):
        self.llm = llm_engine

    def create_plan(self, instruction: str):
        plan = self.llm.interpret_instruction(instruction)

        if "actions" not in plan or not plan["actions"]:
            instruction_lower = instruction.lower()

            # --- WhatsApp file ---
            if "whatsapp" in instruction_lower and "send" in instruction_lower and "file" in instruction_lower:
                # Extract contact
                contact_match = re.search(r'to (.+?) via whatsapp', instruction_lower)
                contact = contact_match.group(1).strip() if contact_match else "Unknown"

                # Extract file path
                file_match = re.search(r'file "(.*?)"', instruction)
                file_path = file_match.group(1).strip() if file_match else ""

                plan = {
                    "goal": "Send WhatsApp file",
                    "actions": [
                        {"tool": "open_whatsapp", "args": {}},
                        {"tool": "send_whatsapp_file", "args": {"contact": contact, "file_path": file_path}}
                    ]
                }

            # --- WhatsApp message ---
            elif "whatsapp" in instruction_lower and "send" in instruction_lower:
                match = re.search(r'"(.*?)"', instruction)
                message = match.group(1) if match else "Hello"
                contact_match = re.search(r'to (.+?) via whatsapp', instruction_lower)
                contact = contact_match.group(1).strip() if contact_match else "Unknown"

                plan = {
                    "goal": "Send WhatsApp message",
                    "actions": [
                        {"tool": "open_whatsapp", "args": {}},
                        {"tool": "send_whatsapp_message", "args": {"contact": contact, "message": message}}
                    ]
                }

            # --- Notepad ---
            elif "notepad" in instruction_lower:
                match = re.search(r'"(.*?)"', instruction)
                text = match.group(1) if match else ""
                filename_match = re.search(r'save as (.+)', instruction_lower)
                filename = filename_match.group(1).strip() if filename_match else "test.txt"
                plan = {
                    "goal": "Write text in Notepad",
                    "actions": [
                        {"tool": "open_notepad", "args": {}},
                        {"tool": "type_text", "args": {"text": text}},
                        {"tool": "save_as", "args": {"filename": filename}}
                    ]
                }

            else:
                plan = {"goal": "unknown", "actions": []}

        return plan