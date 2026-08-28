import os
import json
from typing import List, Dict, Any
from groq import Groq
from dotenv import load_dotenv
from src.core.tool_registry import ToolRegistry

load_dotenv()

class RawReActAgent:
    """
    ?? A Raw ReAct Agent (Hand-Built from Scratch).
    
    This agent follows the classic 3-step loop:
    1. REASON: LLM decides what to do based on the goal and previous steps.
    2. ACT: LLM requests a tool call from our ToolRegistry.
    3. OBSERVE: Python executes the tool and gives the output back to the LLM.
    
    Loops until the task is complete OR until max_steps is reached.
    """
    def __init__(
        self,
        system_prompt: str,
        tools: ToolRegistry,
        model: str = "llama-3.3-70b-versatile",
        max_steps: int = 5
    ):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY is not set in your .env file.")
        
        self.client = Groq(api_key=self.api_key)
        self.system_prompt = system_prompt
        self.tools = tools
        self.model = model
        self.max_steps = max_steps

    def run(self, user_goal: str) -> str:
        """
        Executes the autonomous ReAct loop for a given user goal.
        """
        # Initialize conversation history with System Prompt and User Goal
        messages: List[Dict[str, Any]] = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_goal}
        ]

        print(f"\n?? [Agent Starting Goal]: {user_goal}")

        # The Autonomous Agent Loop
        for step in range(1, self.max_steps + 1):
            print(f"\n--- ?? Step {step} of {self.max_steps} ---")

            # 1. REASON: Ask LLM what to do next
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=self.tools.get_schemas() if self.tools.get_schemas() else None,
                tool_choice="auto" if self.tools.get_schemas() else "none"
            )

            assistant_msg = response.choices[0].message
            tool_calls = assistant_msg.tool_calls

            # Append the assistant's response to our conversation memory
            messages.append(assistant_msg)

            # Check if the AI has finished (No tool calls requested)
            if not tool_calls:
                print("? [Agent Finished]: Goal completed without needing further tools.")
                return assistant_msg.content or "Task completed."

            # 2. ACT & 3. OBSERVE: Execute each tool requested by the AI
            for tool_call in tool_calls:
                func_name = tool_call.function.name
                func_args = json.loads(tool_call.function.arguments)

                print(f"??? [ACT]: AI chose tool '{func_name}' with arguments: {func_args}")

                # Execute the tool using our ToolRegistry
                observation = self.tools.execute(func_name, func_args)
                print(f"?? [OBSERVE]: Tool returned: {observation}")

                # Feed the tool observation back to the AI
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": func_name,
                    "content": observation
                })

        return "?? Stopped: Reached maximum steps limit before completing the task."
