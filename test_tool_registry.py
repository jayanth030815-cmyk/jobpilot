from src.core.tool_registry import ToolRegistry
import json

# 1. Create our tool box
registry = ToolRegistry()

# 2. Add our first tool using the @registry.register decorator
@registry.register(
    name="calculate_salary_range",
    description="Calculates estimated salary based on years of experience.",
    parameters={
        "type": "object",
        "properties": {
            "years_of_experience": {
                "type": "integer",
                "description": "Number of years of relevant experience"
            },
            "role_level": {
                "type": "string",
                "description": "Level of the role (e.g., 'Junior', 'Senior', 'Staff')"
            }
        },
        "required": ["years_of_experience", "role_level"]
    }
)
def calculate_salary_range(years_of_experience: int, role_level: str) -> str:
    salary = 70000 + (years_of_experience * 10000)
    if role_level.lower() == "senior":
        salary += 30000
    elif role_level.lower() == "staff":
        salary += 60000
    return f"Estimated Salary Range for {role_level} (${salary:,} - ${salary + 25000:,})"

# 3. Test: Check the schemas we can give to the AI
print("?? Schemas ready to send to the AI:")
print(json.dumps(registry.get_schemas(), indent=2))

# 4. Test: Simulate the AI asking to execute the tool
print("\n? Simulating AI executing the tool:")
result = registry.execute(
    name="calculate_salary_range",
    arguments={"years_of_experience": 5, "role_level": "Senior"}
)
print("Result:", result)
