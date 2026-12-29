import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def summarize_paper(paper_text: str) -> str:
    """Generate a structured 5-point summary of a research paper using Gemini."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in .env file.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    Read the following research paper text and provide a clear, concise summary in English using exactly 5 bullet points:
    1. Problem (What problem does this paper address?)
    2. Method / Architecture (How did the authors solve it?)
    3. Key Result (What is the most important finding?)
    4. Limitation (What challenges or gaps remain?)
    5. One-Line Takeaway (Core essence of the paper in one sentence)

    Paper Text:
    {paper_text[:15000]}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    return response.text