def study_summarizer(notes: str):
    prompt = f"""
    You are a helpful study assistant.

    Return your answer in this format:

    ### Summary
    ...

    ### Key Points
    - ...
    - ...

    ### Simple Explanation
    ...

    Notes:
    {notes}
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",  # you can change this!
        messages=[
            {"role": "system", "content": "You are an expert tutor."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    return response.choices[0].message.content

def summarizer_agent(notes: str, client):
    prompt = f"""
    Summarize the notes and extract key points.

    Format:
    ### Summary
    ...

    ### Key Points
    - ...
    - ...

    Notes:
    {notes}
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5
    )

    return response.choices[0].message.content

def quiz_agent(summary_output: str, client):
    prompt = f"""
    Based on the following study material, create 3 quiz questions.

    Include:
    - 2 multiple choice
    - 1 short answer

    Material:
    {summary_output}
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content

def explainer_agent(notes: str, client):
    prompt = f"""
    Explain this topic in the simplest way possible, like teaching a beginner.

    Use:
    - analogies
    - simple language

    Topic:
    {notes}
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8
    )

    return response.choices[0].message.content

def run_study_pipeline(notes: str, client):
    print("\n--- Summarizer Agent Running ---")
    summary = summarizer_agent(notes, client)

    print("\n--- Quiz Agent Running ---")
    quiz = quiz_agent(summary, client)

    print("\n--- Explainer Agent Running ---")
    explanation = explainer_agent(notes, client)

    return {
        "summary": summary,
        "quiz": quiz,
        "explanation": explanation
    }

def read_notes_from_file(file_path: str) -> str:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("❌ File not found.")
        return ""
     
# Step 1 — Define Available Tools
def available_agents():
    return {
        "summarize": summarizer_agent,
        "quiz": quiz_agent,
        "explain": explainer_agent
    }
    
    
# 🧠 Step 2 — Orchestrator Agent
def orchestrator_agent(notes: str, client):
    prompt = f"""
    You are an AI orchestrator managing study tasks.

    Available actions:
    - summarize: summarize notes
    - quiz: generate quiz questions
    - explain: explain simply

    Decide which actions to take.

    Return ONLY a JSON list like:
    ["summarize", "quiz", "explain"]

    Notes:
    {notes}
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content

# 🔍 Step 3 — Parse Plan
import json
from xmlrpc import client

def parse_plan(plan_text: str):
    try:
        return json.loads(plan_text)
    except:
        print("⚠️ Failed to parse plan. Defaulting to all agents.")
        return ["summarize", "quiz", "explain"]
    
# 🔗 Step 4 — Dynamic Execution Engine

def run_with_orchestrator(notes: str, client):
    agents = available_agents()

    print("\n🧠 Orchestrator deciding...\n")
    plan_text = orchestrator_agent(notes, client)
    print("Plan:", plan_text)

    plan = parse_plan(plan_text)

    results = {}
    summary_output = None

    for step in plan:
        if step == "summarize":
            print("\n--- Running Summarizer ---")
            summary_output = agents["summarize"](notes, client)
            results["summary"] = summary_output

        elif step == "quiz":
            print("\n--- Running Quiz Agent ---")
            input_data = summary_output if summary_output else notes
            results["quiz"] = agents["quiz"](input_data, client)

        elif step == "explain":
            print("\n--- Running Explainer ---")
            results["explanation"] = agents["explain"](notes, client)

    return results





if __name__ == "__main__":
    import os
    from openai import OpenAI
    from dotenv import load_dotenv

    load_dotenv()

    client = OpenAI(
        api_key=os.getenv("OPENROUTER_API_KEY"),
        base_url="https://openrouter.ai/api/v1"
    )

    file_path = input("Enter file path (default: notes.md): ") or "notes.md"

    notes = read_notes_from_file(file_path)
    
    # ▶️ Step 5 — Main Runner
    result = run_with_orchestrator(notes, client)