import ollama


def extract_skills(resume_text):

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"""
Extract all technical skills from this resume.

Return only a comma-separated list.

Resume:
{resume_text}
"""
            }
        ]
    )

    return response["message"]["content"]


def generate_summary(resume_text):

    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": f"""
Summarize this resume in 3-4 lines for a recruiter.

Resume:
{resume_text}
"""
            }
        ]
    )

    return response["message"]["content"]