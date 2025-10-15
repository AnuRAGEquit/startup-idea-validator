def idea_analysis_prompt(idea: str) -> str:
    return f"""
You are a startup advisor and analyst. Analyze the following startup idea in depth. 
Provide your insights in 7 sections:

1. **Idea Summary** - Briefly summarize the idea.
2. **Target Audience** - Who is this idea for?
3. **Unique Value Proposition** - What makes it different?
4. **Market Trends** - Are there supporting trends or demands?
5. **Competitor Landscape** - What existing solutions are similar?
6. **Risks & Challenges** - What could go wrong?
7. **Suggestions to Improve** - How can the idea be strengthened?

Startup Idea: "{idea}"
Respond in markdown format.
"""