import json
from pathlib import Path
class Memory:
    """
    Simple in-memory storage for instructions and execution results.
    """
    def __init__(self):
        self.user_instructions = []
        self.plans_executed = []

    def add_user_instruction(self, instruction: str):
        self.user_instructions.append(instruction)
        print(f"[Memory] Stored instruction: {instruction}")

    def add_plan_result(self, plan: dict):
        self.plans_executed.append(plan)
        print(f"[Memory] Stored plan result: {plan}")

    def get_instructions(self):
        return self.user_instructions

    def get_plans(self):
        return self.plans_executed