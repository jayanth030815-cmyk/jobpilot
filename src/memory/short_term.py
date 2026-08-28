from typing import Dict, Any, Optional
from langgraph.checkpoint.memory import MemorySaver

class ShortTermMemory:
    """
    🧠 Short-Term Memory (The Desk).
    
    Uses LangGraph's MemorySaver checkpointer to remember what happened
    in the CURRENT conversation session.
    
    Each user gets a unique 'thread_id' (like a session ticket).
    """
    def __init__(self):
        self.checkpointer = MemorySaver()

    def get_config(self, thread_id: str) -> Dict[str, Any]:
        """Returns the configuration dict required by LangGraph for a session."""
        return {"configurable": {"thread_id": thread_id}}
