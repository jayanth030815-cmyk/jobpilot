from src.memory.short_term import ShortTermMemory
from src.memory.long_term import LongTermMemory

print("="*50)
print("TESTING DUAL-LAYER MEMORY SYSTEM")
print("="*50)

# ==========================================
# 1. TEST LONG-TERM MEMORY (The Filing Cabinet)
# ==========================================
print("\n[1. Long-Term Memory Demo: Filing Cabinet]")
long_term = LongTermMemory()

# Store candidate background
long_term.add_experience(
    category="Work Experience",
    content="Built high-performance microservices and REST APIs using FastAPI, Docker, and PostgreSQL.",
    tags=["FastAPI", "Docker", "PostgreSQL", "Backend"]
)

long_term.add_experience(
    category="AI Project",
    content="Designed an autonomous multi-agent platform using Python, LangGraph, and Groq LLMs.",
    tags=["LangGraph", "Python", "Groq", "AI", "Multi-Agent"]
)

long_term.add_experience(
    category="Frontend",
    content="Developed interactive web dashboards using React, TailwindCSS, and Vite.",
    tags=["React", "Frontend", "TailwindCSS"]
)

print("Saved 3 candidate experiences into permanent memory.")

# Searching for keywords
target_keywords = ["LangGraph", "Docker", "AI"]
print(f"\nSearching for candidate experiences matching: {target_keywords}...")

results = long_term.search_relevant_experience(target_keywords)
for idx, res in enumerate(results, 1):
    print(f"\n   Match #{idx} (Score: {res['score']}) [{res['category']}]:")
    print(f"   \"{res['content']}\"")


# ==========================================
# 2. TEST SHORT-TERM MEMORY (The Desk)
# ==========================================
print("\n" + "-"*50)
print("[2. Short-Term Working Memory Demo: The Desk]")
short_term = ShortTermMemory()

# Simulate two different user sessions (Thread A and Thread B)
config_user_1 = short_term.get_config(thread_id="user_session_jayant_101")
config_user_2 = short_term.get_config(thread_id="user_session_alex_202")

print(f"User 1 Session Config: {config_user_1}")
print(f"User 2 Session Config: {config_user_2}")
print("LangGraph checkpointer isolates conversation memory per thread_id!")
