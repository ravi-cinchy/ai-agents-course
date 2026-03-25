import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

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

if __name__ == "__main__":
    notes = input("Enter your study notes:\n")

    result = study_summarizer(notes)
    print("\n--- OUTPUT ---\n")
    print(result)