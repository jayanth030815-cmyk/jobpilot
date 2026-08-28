from typing import TypedDict, List, Annotated, Optional
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class JobPilotState(TypedDict):
    """
    ?? The Shared Whiteboard (State) for JobPilot.
    
    Every agent in our system reads from and writes to this whiteboard.
    As the job search workflow progresses, each agent fills in its section.
    """
    # 1. Inputs
    job_description: str
    resume_content: str
    
    # 2. Extracted Analysis (Filled by JD Analyzer)
    job_title: Optional[str]
    required_skills: List[str]
    
    # 3. Tailored Artifacts (Filled by Resume & Cover Letter Agents)
    tailored_bullets: List[str]
    cover_letter: Optional[str]
    interview_questions: List[str]
    
    # 4. Quality & Reflection (Filled by Critic Agent)
    critic_feedback: Optional[str]
    review_score: int          # Score from 0 to 100
    revision_count: int        # Tracks how many times we revised
    
    # 5. Conversational History (Automatic reducer: appends new messages)
    messages: Annotated[List[BaseMessage], add_messages]
