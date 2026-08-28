# ??? JobPilot System Architecture

## 1. High-Level Flow
1. **User Input**: User submits a Job Posting URL/Text and their Base Resume.
2. **Supervisor Agent**: Decomposes the task into subtasks and routes work to specialized worker agents.
3. **Specialized Workers**:
   - JD Analyzer: Parses job requirements into structured data.
   - Resume Tailor: Aligns candidate experience with job requirements.
   - Cover Letter Agent: Generates tailored cover letter draft.
   - Interview Prep Agent: Prepares likely technical questions and answers.
4. **Critic Agent (Reflection Loop)**: Evaluates the draft package against quality rubrics. If score < 85%, loops back with specific revision instructions.
5. **Guardrails & Safety**: Ensures recursion limits and cost bounds are enforced.
6. **Final Package**: Delivers polished resume bullet points, cover letter, and interview prep brief.
