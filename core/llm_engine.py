import subprocess
import json
import re


class LLMEngine:
    def __init__(self, model="deepseek-r1:7b"):
        self.model = model

    def generate(self, prompt: str) -> str:
        """
        Sends prompt to Ollama model and returns raw output
        """
        result = subprocess.run(
            ["ollama", "run", self.model, prompt],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        return result.stdout.strip()

    def interpret_instruction(self, text: str) -> dict:
        """
        Converts user instruction into structured JSON plan
        """

        system_prompt = f"""
You are a professional AI agent that converts instructions into structured JSON plans.

AVAILABLE TOOLS:

1. open_whatsapp
   args: none

2. send_whatsapp_message
   args:
     - contact (string)
     - message (string)

3. send_whatsapp_file
   args:
     - contact (string)
     - file_path (string)
     - caption (string, optional)


STRICT RULES:

- Always return VALID JSON.
- Return ONLY JSON.
- No explanations.
- No markdown.
- No extra text.


EXTRACTION RULES:

file_path:
  Extract the first text inside double quotes.

contact:
  Extract the text after the word "to"
  and before the words:
  "via", "on", "using", or "with".

caption:
  If the instruction contains the phrase "with the message",
  then extract EVERYTHING after "with the message"
  until the end of the instruction.
  The caption may or may not be inside quotes.
  If "with the message" exists, you MUST include caption.


LOGIC:

- If instruction says send file → use:
  open_whatsapp
  send_whatsapp_file

- If instruction says send message → use:
  open_whatsapp
  send_whatsapp_message

- Ignore words like:
  "via WhatsApp"
  "on WhatsApp"
  "using WhatsApp"


JSON FORMAT:

{{
  "goal": "...",
  "actions": [
    {{
      "tool": "...",
      "args": {{}}
    }}
  ]
}}


Instruction:
{text}
"""

        response = self.generate(system_prompt)

        print("\n[LLM RAW RESPONSE]")
        print(response)

        # Safe JSON extraction
        try:
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            else:
                raise ValueError("No JSON found")
        except Exception as e:
            print("[LLM] JSON parsing failed:", e)
            return {"goal": "unknown", "actions": []}