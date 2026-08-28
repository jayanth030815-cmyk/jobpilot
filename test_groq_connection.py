import os
import json
from dotenv import load_dotenv
from groq import Groq

# 1. Load environment variables
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("??  Warning: GROQ_API_KEY is not set in your .env file.")
    print("Please create a .env file from .env.example and add your key.")
    exit(1)

client = Groq(api_key=api_key)

# 2. Define a local mock function
def extract_job_skills(job_title: str, required_skills: list[str]) -> str:
    """Mock function that saves extracted skills."""
    return f"Successfully extracted {len(required_skills)} skills for role: {job_title}"

# 3. Define the tool schema for the LLM
tools = [
    {
        "type": "function",
        "function": {
            "name": "extract_job_skills",
            "description": "Extracts the required technical skills from a job description.",
            "parameters": {
                "type": "object",
                "properties": {
                    "job_title": {
                        "type": "string",
                        "description": "The title of the job (e.g. Senior AI Engineer)"
                    },
                    "required_skills": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of required technologies or skills mentioned"
                    }
                },
                "required": ["job_title", "required_skills"]
            }
        }
    }
]

# 4. Test prompt that triggers tool calling
messages = [
    {
        "role": "system",
        "content": "You are JobPilot's JD Analyzer. Always extract structured requirements using the provided tool."
    },
    {
        "role": "user",
        "content": "We need a Staff AI Engineer skilled in Python, LangGraph, Groq, and FastAPI to lead agent architecture."
    }
]

print("?? Sending request to Groq (llama-3.3-70b-versatile)...")
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)

response_message = response.choices[0].message
tool_calls = response_message.tool_calls

if tool_calls:
    for tool_call in tool_calls:
        func_name = tool_call.function.name
        func_args = json.loads(tool_call.function.arguments)
        print(f"\n? Tool Call Triggered by LLM:")
        print(f"   Function: {func_name}")
        print(f"   Arguments: {json.dumps(func_args, indent=2)}")
        
        # Execute the function locally
        if func_name == "extract_job_skills":
            result = extract_job_skills(**func_args)
            print(f"\n? Python Local Execution Result: {result}")
else:
    print("\n?? Plain text response (No tool called):")
    print(response_message.content)
