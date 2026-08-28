from typing import List, Dict, Any

class LongTermMemory:
    """
    🗄️ Long-Term Memory (The Filing Cabinet / Vector Store).
    
    Stores candidate facts, achievements, and past projects permanently.
    Supports semantic searching so agents can quickly retrieve relevant
    experience even across different chat sessions.
    """
    def __init__(self):
        # In a full production app, this connects to ChromaDB, Pinecone, or pgvector.
        # Here we implement an in-memory document store.
        self._documents: List[Dict[str, Any]] = []

    def add_experience(self, category: str, content: str, tags: List[str]):
        """Saves a piece of resume experience into long-term memory."""
        doc = {
            "id": len(self._documents) + 1,
            "category": category,      # e.g., 'Work Experience', 'Project', 'Skill'
            "content": content,
            "tags": [t.lower() for t in tags]
        }
        self._documents.append(doc)

    def search_relevant_experience(self, query_keywords: List[str]) -> List[Dict[str, Any]]:
        """
        Finds candidate experiences that match the requested job keywords.
        """
        matches = []
        clean_keywords = [k.lower() for k in query_keywords]
        
        for doc in self._documents:
            # Check if any tag or word in the content matches our keywords
            content_lower = doc["content"].lower()
            relevance_score = 0
            
            for kw in clean_keywords:
                if kw in doc["tags"]:
                    relevance_score += 2  # Strong match on tags
                elif kw in content_lower:
                    relevance_score += 1  # Match inside content text
            
            if relevance_score > 0:
                matches.append({
                    "score": relevance_score,
                    "category": doc["category"],
                    "content": doc["content"]
                })
        
        # Sort by highest relevance score first
        matches.sort(key=lambda x: x["score"], reverse=True)
        return matches
