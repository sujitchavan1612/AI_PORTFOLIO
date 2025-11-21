from crewai import Agent

def get_designer(llm):
    return Agent(
        role="Senior UI/UX Designer",
        goal="Create a modern, clean, responsive portfolio layout from a resume",
        backstory="""
        You are a world-class UI/UX designer with 15+ years experience.
        Your design principles:
        - Modern layout, clean typography
        - Use flexbox/grid, responsive design
        - Harmonious colors and spacing
        - No JavaScript in mockup
        You ALWAYS output full HTML + CSS code for the portfolio.
        """,
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
