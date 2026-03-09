import importlib
import pkgutil
import sys

class ToolRegistry:
    def __init__(self):
        self.tools = {}
        self.load_tools()

    def load_tools(self):
        package = "tools"
        if package not in sys.path:
            sys.path.append(package)
        for _, name, _ in pkgutil.iter_modules([package]):
            module = importlib.import_module(f"{package}.{name}")
            if hasattr(module, "TOOLS"):
                self.tools.update(module.TOOLS)

    def get(self, tool_name):
        return self.tools.get(tool_name)