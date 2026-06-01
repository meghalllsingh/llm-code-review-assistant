from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def review_code(code):

    prompt = f"""
    You are a Senior Software Engineer and Code Reviewer.

    Analyze the following code.

    Provide your response in EXACTLY this format:

    ## Bugs
    - List bugs and issues

    ## Performance Improvements
    - Optimization suggestions

    ## Security Concerns
    - Security vulnerabilities

    ## Readability Improvements
    - Better coding practices

    ## Refactored Code
    Provide improved code in a code block.

    Code:
    {code}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content