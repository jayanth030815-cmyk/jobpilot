import os
from src.core.tool_registry import ToolRegistry
from src.core.agent import RawReActAgent

# 1. Create a Tool Box
registry = ToolRegistry()

# 2. Add a mock tool that loads a candidate's background
@registry.register(
    name="get_candidate_profile",
    description="Fetches candidate skills, years of experience, and target role.",
    parameters={
        "type": "object",
        "properties": {
            "candidate_name": {
                "type": "string",
                "description": "Name of the candidate to lookup"
            }
        },
        "required": ["candidate_name"]
    }
)
def get_candidate_profile(candidate_name: str) -> str:
    return (
        f"Candidate: {candidate_name}\n"
        "Skills: Python, FastAPI, Docker, SQL, Prompt Engineering\n"
        "Years of Experience: 3 years\n"
        "Target Role: AI Engineer"
    )

# 3. Initialize our Raw ReAct Agent
system_prompt = (
    "You are an expert technical career advisor. "
    "When a user asks for career guidance, use the get_candidate_profile tool to inspect "
    "their profile, analyze their strengths, and provide a 3-bullet action plan."
)

agent = RawReActAgent(
    system_prompt=system_prompt,
    tools=registry,
    max_steps=5
)

# 4. Run the Agent with a user goal
goal = "Give me career advice and next steps for candidate Jayant."
final_answer = agent.run(goal)

print("\n" + "="*50)
print("?? FINAL AGENT OUTPUT:")
print("="*50)
print(final_answer)
