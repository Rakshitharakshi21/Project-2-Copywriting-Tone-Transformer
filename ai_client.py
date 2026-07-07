# ai_client.py
import os
from groq import Groq
from dotenv import load_dotenv

# Load the environment variables from the .env file we made in Step 2
load_dotenv()

# Initialize the Groq client using the secure API key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_copy(prompt: str, temperature: float = 0.7, top_p: float = 0.9) -> str:
    """
    Sends the compiled prompt to the AI model and returns the generated text.
    """
    try:
        # Make the API call with the hyperparameters
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant", # A very fast, capable model available for free on Groq
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=temperature, 
            top_p=top_p               
        )
        
        # Extract and return just the text response
        return response.choices[0].message.content
        
    except Exception as e:
        return f"An error occurred while calling the AI: {e}"