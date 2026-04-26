import os
from dotenv import load_dotenv
from openai import OpenAI
import re
import json

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)
def ask_ai(prompt):
    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content
def run_agent(user_input):

    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content

def extract_skills(jd,resume):
    prompt = f"""
    Extract required skills from job description:
    {jd}

    Extract candidate skills from resume:
    {resume}

    Rules:
    -Do Not include job titles like 'Java Developer'
    -Only include skills like java, spring, sql, etc.

    Return ONLY valid JSON. No explanation. NO text.
    Format:
    {{
      "jd_skills": ["Skill1","Skill2"],
      "resume_skills":["Skill3","Skill4"]
    }}
    """
    response = ask_ai(prompt)
    try:
        json_text = re.search(r"\{.*\}", response, re.DOTALL).group()
        return json.loads(json_text)
    except:
        print("⚠️ AI returned invalid format. Raw response:\n", response)
        return {"jd_skills": [], "resume_skills": []}

def assess_skill(skill):
    prompt = f"""
    Ask 2-3 interview questions to assess proficiency in {skill}.
    """
    return ask_ai(prompt)

def analyze_gap(jd_skills,resume_skills):
    prompt = f"""
    Compare these:

    Job Skills: {jd_skills}
    Candidate Skills: {resume_skills}
   
     Rules:
     -Do Not add any new skills
     -ONLY use skills from the JOB skills list
     -Missing skills must be from Job skills only

    Explain:
    1. Strengths of candidate
    2. Missing skills
    3. Overall fit (Good / Moderate / Poor)

    Keep it short and professional.
    """
    return ask_ai(prompt)


def generate_learning_plan(missing_skills):
    prompt = f"""
    For these missing skills: {missing_skills}

    Create a learning plan:
    - Topics
    - Resources (YouTube, courses)
    - Time required
    """
    return ask_ai(prompt)
