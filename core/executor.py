class Executor:
    def __init__(self, registry, improver):
        self.registry = registry
        self.improver = improver

    def execute_plan(self, plan):
        for action in plan.get("actions", []):
            tool = self.registry.get(action["tool"])
            if not tool:
                print(f"[Agent] Tool {action['tool']} missing. Generating...")
                self.improver.create_tool(action)
                tool = self.registry.get(action["tool"])

            success = False
            for _ in range(3):
                try:
                    if tool:
                        tool(**action.get("args", {}))
                        success = True
                        break
                except Exception as e:
                    print(f"[Agent] Error executing {action['tool']}: {e}")
                    self.improver.fix_tool(action, str(e))
            if not success:
                print(f"[Agent] Failed to execute {action['tool']}")