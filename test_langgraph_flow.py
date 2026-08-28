from typing import Dict, Any
from langgraph.graph import StateGraph, START, END
from src.core.state import JobPilotState

# ==========================================
# 1. DEFINE OUR GRAPH NODES (The Stations)
# ==========================================

def analyze_jd_node(state: JobPilotState) -> Dict[str, Any]:
    """Station 1: Extracts skills from the job description."""
    print("\n[Node 1: JD Analyzer] Reading Job Description...")
    jd = state.get("job_description", "")
    
    # Extraction logic
    skills = ["Python", "LangGraph", "FastAPI", "Docker"]
    title = "Senior AI Engineer"
    
    print(f"   -> Extracted Role: {title}")
    print(f"   -> Extracted Skills: {skills}")
    return {
        "job_title": title,
        "required_skills": skills
    }

def tailor_resume_node(state: JobPilotState) -> Dict[str, Any]:
    """Station 2: Matches candidate experience to extracted skills."""
    print("\n[Node 2: Resume Tailor] Rewriting bullet points...")
    skills = state.get("required_skills", [])
    
    bullets = [
        f"Engineered production multi-agent systems using {skills[0]} and {skills[1]}.",
        f"Built asynchronous REST APIs with {skills[2]} deployed in {skills[3]} containers."
    ]
    
    print("   -> Generated 2 tailored bullet points!")
    return {
        "tailored_bullets": bullets,
        "revision_count": state.get("revision_count", 0) + 1
    }

def critic_node(state: JobPilotState) -> Dict[str, Any]:
    """Station 3: Evaluates the quality of the tailored resume."""
    print("\n[Node 3: Critic] Evaluating quality of resume bullets...")
    rev_count = state.get("revision_count", 0)
    
    # First time = Score 75 (Needs revision)
    # Second time = Score 95 (Approved!)
    if rev_count < 2:
        score = 75
        feedback = "Add more quantitative metrics (e.g., % improvement)."
        print(f"   [FAIL] Review Score: {score}/100. Needs improvement: {feedback}")
    else:
        score = 95
        feedback = "Excellent bullet points with strong technical impact."
        print(f"   [PASS] Review Score: {score}/100. Approved!")
        
    return {
        "review_score": score,
        "critic_feedback": feedback
    }

# ==========================================
# 2. CONDITIONAL ROUTING EDGE (The Switch)
# ==========================================

def should_revise_or_finish(state: JobPilotState) -> str:
    """Decides whether to loop back for revision or finish."""
    score = state.get("review_score", 0)
    if score >= 85:
        print("\n[Router]: Score is high (>=85). Routing to FINISH!")
        return "approved"
    else:
        print("\n[Router]: Score is low (<85). Looping back to Resume Tailor for revision!")
        return "needs_revision"

# ==========================================
# 3. BUILD AND COMPILE THE STATEGRAPH
# ==========================================

workflow = StateGraph(JobPilotState)

# Add Nodes
workflow.add_node("analyze_jd", analyze_jd_node)
workflow.add_node("tailor_resume", tailor_resume_node)
workflow.add_node("critic", critic_node)

# Add Edges (The Tracks)
workflow.add_edge(START, "analyze_jd")
workflow.add_edge("analyze_jd", "tailor_resume")
workflow.add_edge("tailor_resume", "critic")

# Add Conditional Edge (The Branching Logic)
workflow.add_conditional_edges(
    "critic",
    should_revise_or_finish,
    {
        "needs_revision": "tailor_resume",
        "approved": END
    }
)

# Compile into a runnable application!
app = workflow.compile()

# ==========================================
# 4. RUN THE GRAPH!
# ==========================================
if __name__ == "__main__":
    initial_input: JobPilotState = {
        "job_description": "Looking for a Senior AI Engineer with Python, LangGraph, and FastAPI.",
        "resume_content": "3 years experience in Python backend development.",
        "job_title": None,
        "required_skills": [],
        "tailored_bullets": [],
        "cover_letter": None,
        "interview_questions": [],
        "critic_feedback": None,
        "review_score": 0,
        "revision_count": 0,
        "messages": []
    }

    print("Running LangGraph JobPilot Workflow...\n" + "="*50)
    final_output = app.invoke(initial_input)
    
    print("\n" + "="*50)
    print("WORKFLOW COMPLETE!")
    print("="*50)
    print(f"Final Score: {final_output['review_score']}/100")
    print(f"Total Revisions: {final_output['revision_count']}")
    print("Final Bullets:")
    for b in final_output["tailored_bullets"]:
        print(f" - {b}")
