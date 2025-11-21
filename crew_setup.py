from crewai import Crew, LLM
from agents.designer_agent import get_designer
from agents.coder_agent import get_coder
from tasks.design_task import design_task
from tasks.code_task import code_task
from dotenv import load_dotenv
import os
import re

load_dotenv()

llm = LLM(
    model="gemini/gemini-2.0-flash",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.7
)

def clean_html_output(text):
    text = re.sub(r'```html\s*', '', text)
    text = re.sub(r'```\s*$', '', text)
    text = re.sub(r'```', '', text)
    html_match = re.search(r'<!DOCTYPE[^>]*>.*?</html>', text, re.DOTALL | re.IGNORECASE)
    if html_match:
        return html_match.group(0)
    html_match = re.search(r'<html[^>]*>.*?</html>', text, re.DOTALL | re.IGNORECASE)
    if html_match:
        return html_match.group(0)
    return text.strip()

def run_portfolio_design(resume_text, user_prompt="A modern, clean portfolio"):
    designer = get_designer(llm)
    task = design_task(designer, resume_text, user_prompt)
    crew = Crew(agents=[designer], tasks=[task], verbose=True)
    result = crew.kickoff()
    raw_output = getattr(result, "raw", str(result))
    return clean_html_output(raw_output)

def run_portfolio_code(mockup_html):
    coder = get_coder(llm)
    task = code_task(coder, mockup_html)
    crew = Crew(agents=[coder], tasks=[task], verbose=True)
    result = crew.kickoff()
    raw_output = getattr(result, "raw", str(result))
    return clean_html_output(raw_output)
