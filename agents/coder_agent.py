from crewai import Agent

def get_coder(llm):
    return Agent(
        role="Senior Frontend Developer",
        goal="Transform a portfolio mockup into production-ready HTML/CSS/JS",
        backstory="""
        You are an expert frontend developer.
        Requirements:
        - Fully functional portfolio code
        - Responsive design, animations, interactivity
        - Contact forms working
        - Embedded CSS/JS, mobile-friendly
        - No placeholders
        You ALWAYS output a full HTML file.
        """,
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
