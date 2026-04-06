import os
import requests
import pandas as pd
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def ask_data_ai(df: pd.DataFrame, question: str) -> str:
    """
    Query the OpenRouter AI model with a sample of the dataframe and a user question.

    Args:
        df: The pandas DataFrame containing the data.
        question: The user's question regarding the data.

    Returns:
        The AI model's response or an error message.
    """
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "Error: OPENROUTER_API_KEY environment variable is missing."

    prompt = (
        f"Here is a dataset sample:\n{df.head(10).to_string(index=False)}\n\n"
        f"Question: {question}\nAnswer:"
    )
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com"  
    }

    data = {
        "model": "mistralai/mixtral-8x7b-instruct",
        "messages": [{"role": "user", "content": prompt}]
    }

    try:
        res = requests.post(
            "https://openrouter.ai/api/v1/chat/completions", 
            headers=headers, 
            json=data, 
            timeout=30
        )
        res.raise_for_status()  # Detect HTTP errors
        return res.json().get('choices', [{}])[0].get('message', {}).get('content', "No answer returned.")
    except requests.exceptions.RequestException as e:
        return f"Error during API request: {str(e)}"

