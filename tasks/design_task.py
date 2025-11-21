from crewai import Task

def design_task(agent, resume_text, user_prompt):
    return Task(
        description=f"""
        Create a clean HTML + CSS portfolio mockup from this resume:

        RESUME:
        {resume_text}

        USER REQUEST:
        {user_prompt}

        Requirements:
        - Modern, responsive design
        - Clean typography and spacing
        - Only HTML + CSS (no JS)
        - Return ONLY HTML + CSS code, no explanations
        """,
        expected_output="HTML + CSS portfolio mockup code",
        agent=agent
    )
