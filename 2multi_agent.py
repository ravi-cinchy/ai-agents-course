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

    if not notes:
        exit()

    result = run_study_pipeline(notes, client)

    print("\n==============================")
    print("📚 SUMMARY:\n", result["summary"])
    print("\n🧠 QUIZ:\n", result["quiz"])
    print("\n🎓 EXPLANATION:\n", result["explanation"])