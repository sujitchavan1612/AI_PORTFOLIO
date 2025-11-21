from crewai import Task

def code_task(agent, mockup_html):
    return Task(
        description=f"""
        Transform this portfolio mockup into production-ready HTML/CSS/JS:

        MOCKUP:
        {mockup_html}

        Requirements:
        - Add full functionality: animations, interactive buttons, forms
        - Ensure mobile responsiveness
        - Clean semantic HTML, modern CSS, efficient JS
        - No placeholders, production-ready
        - Return ONLY the full HTML code
        """,
        expected_output="Production-ready HTML portfolio with embedded CSS/JS",
        agent=agent
    )
