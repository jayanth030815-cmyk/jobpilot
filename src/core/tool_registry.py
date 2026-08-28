import inspect
import json
from typing import Callable, Any, Dict, List

class ToolRegistry:
    """
    ?? The Tool Registry (The Central Tool Box).
    
    This class stores all Python functions that our AI agents are allowed to use.
    It automatically converts normal Python functions into JSON schemas for the AI,
    and runs the functions when the AI requests them.
    """
    def __init__(self):
        # A dictionary where:
        # Key = function name (e.g. 'read_pdf')
        # Value = the actual Python function object
        self._tools: Dict[str, Callable] = {}
        
        # A dictionary storing the JSON schema for each function
        self._schemas: Dict[str, dict] = {}

    def register(self, name: str, description: str, parameters: dict):
        """
        Decorator or helper to register a new Python function into the tool box.
        """
        def decorator(func: Callable):
            self._tools[name] = func
            self._schemas[name] = {
                "type": "function",
                "function": {
                    "name": name,
                    "description": description,
                    "parameters": parameters
                }
            }
            return func
        return decorator

    def get_schemas(self) -> List[dict]:
        """
        Returns the list of all tool schemas in the format the AI expects.
        """
        return list(self._schemas.values())

    def execute(self, name: str, arguments: dict) -> str:
        """
        Safely finds and executes a tool by name with the provided arguments.
        If something goes wrong, it returns an error message instead of crashing!
        """
        if name not in self._tools:
            return f"? Error: Tool '{name}' not found in registry."

        func = self._tools[name]
        try:
            # Run the actual Python function with the AI's arguments
            result = func(**arguments)
            return str(result)
        except Exception as e:
            return f"? Error executing tool '{name}': {str(e)}"
