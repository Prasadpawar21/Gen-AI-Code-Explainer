import os
from groq import Groq
from groq import BadRequestError
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_explanation(prompt):
    preferred_model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    fallback_models = [
        preferred_model,
        "llama-3.3-70b-versatile",
        "llama-3.1-8b-instant",
    ]

    last_error = None
    for model in dict.fromkeys(fallback_models):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
            )
            return response.choices[0].message.content
        except BadRequestError as error:
            # Try the next model if this one was removed/deprecated.
            if "decommissioned" in str(error).lower():
                last_error = error
                continue
            raise

    raise RuntimeError(
        "No supported Groq model is available. Set GROQ_MODEL in your .env file."
    ) from last_error
