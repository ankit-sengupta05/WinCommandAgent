from core.llm_engine import LLMEngine
from pathlib import Path
import subprocess
import sys

class SelfImprover:
    def __init__(self):
        self.llm = LLMEngine("codellama")  # For code generation

    def create_tool(self, action):
        """
        Dynamically generate a Python module for unknown tools
        """
        prompt = f"""
Write a Python function for this action:
{action}
It should use pyautogui/subprocess as needed.
Return only Python code as a function named '{action['tool']}'.
"""
        code = self.llm.generate(prompt)
        path = Path("tools/generated_tools.py")
        if path.exists():
            path.write_text(path.read_text() + "\n" + code)
        else:
            path.write_text(code)
        print(f"[Agent] Tool {action['tool']} created dynamically.")
        # Try to install dependencies
        self.install_dependencies(code)
        # Test the tool
        self.test_tool(action['tool'])

    def fix_tool(self, action, error):
        """
        Debug a tool if it throws errors
        """
        prompt = f"""
Fix this Python tool for action {action}.
Error: {error}
Return corrected Python code.
"""
        code = self.llm.generate(prompt)
        Path("tools/generated_tools.py").write_text(code)
        print(f"[Agent] Tool {action['tool']} fixed.")
        self.test_tool(action['tool'])

    def install_dependencies(self, code: str):
        """
        Install any required packages dynamically
        """
        import re
        packages = re.findall(r'import (\w+)', code)
        for pkg in packages:
            try:
                __import__(pkg)
            except ImportError:
                subprocess.run([sys.executable, "-m", "pip", "install", pkg])

    def test_tool(self, func_name):
        """
        Test the tool by importing and running a dummy call
        """
        try:
            import importlib
            mod = importlib.import_module("tools.generated_tools")
            func = getattr(mod, func_name)
            # Run with empty args for testing
            func()
            print(f"[Agent] Tool {func_name} tested successfully.")
        except Exception as e:
            print(f"[Agent] Testing {func_name} failed: {e}")