import unittest
from src.core.tool_registry import ToolRegistry
from src.core.state import JobPilotState
from src.memory.short_term import ShortTermMemory
from src.memory.long_term import LongTermMemory
from langgraph.graph import StateGraph, START, END

class TestJobPilotComponents(unittest.TestCase):

    def test_01_tool_registry(self):
        """Test 1: Verify tool registration, schema generation, and safe execution."""
        registry = ToolRegistry()

        @registry.register(
            name="test_multiplier",
            description="Multiplies an integer by 2.",
            parameters={
                "type": "object",
                "properties": {"val": {"type": "integer"}},
                "required": ["val"]
            }
        )
        def multiply_by_two(val: int) -> int:
            return val * 2

        # Verify schema
        schemas = registry.get_schemas()
        self.assertEqual(len(schemas), 1)
        self.assertEqual(schemas[0]["function"]["name"], "test_multiplier")

        # Verify safe execution
        result = registry.execute("test_multiplier", {"val": 15})
        self.assertEqual(result, "30")

    def test_02_long_term_memory(self):
        """Test 2: Verify candidate experience search & ranking."""
        memory = LongTermMemory()
        memory.add_experience(
            category="Work Experience",
            content="Built FastAPI microservices in Docker.",
            tags=["FastAPI", "Docker"]
        )
        
        results = memory.search_relevant_experience(["Docker"])
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["category"], "Work Experience")
        self.assertGreaterEqual(results[0]["score"], 2)

    def test_03_short_term_memory(self):
        """Test 3: Verify session isolation config with thread_id."""
        memory = ShortTermMemory()
        config = memory.get_config("session_jayant_001")
        self.assertEqual(config["configurable"]["thread_id"], "session_jayant_001")

    def test_04_langgraph_workflow(self):
        """Test 4: Verify state transitions and graph compilation."""
        def dummy_analyzer_node(state: JobPilotState):
            return {"job_title": "AI Engineer", "review_score": 90}

        workflow = StateGraph(JobPilotState)
        workflow.add_node("analyzer", dummy_analyzer_node)
        workflow.add_edge(START, "analyzer")
        workflow.add_edge("analyzer", END)
        
        app = workflow.compile()
        output = app.invoke({"job_description": "test", "resume_content": "test"})
        self.assertEqual(output["job_title"], "AI Engineer")
        self.assertEqual(output["review_score"], 90)

if __name__ == "__main__":
    unittest.main()
