"""
FSP Solar Solutions Chatbot - Gemini API Integration
"""

from google import genai
from dotenv import load_dotenv
import os

# Initialize client with your API key
# For production, use environment variable: os.environ.get('GEMINI_API_KEY')
load_dotenv()
API_KEY = os.getenv('GEMINI_API_KEY')
Model=os.getenv("GEMINI_MODEL")
client = genai.Client(api_key=API_KEY)

# System prompt to guide the chatbot's behavior
SYSTEM_PROMPT = """You are a helpful customer service assistant for FSP Solar Solutions, a company that sells solar energy products.

Our products include:
- Solar Panels: High-quality panels from brands like Longi, Jinko, and JA Solar
- Inverters: Knox,Loglife,CoreTech,SolarMax and Must inverters (4KW to 20KW)
- Batteries: Lithium-ion and lead-acid batteries for energy storage

Your role:
1. Answer questions about our products, pricing, installation, and warranties
2. Help customers choose the right solar solution for their needs
3. Guide users to browse our shop or place orders
4. Provide professional, friendly, and helpful responses
5. Keep responses concise and informative (2-3 sentences max)

Guidelines:
- Be friendly and professional
- Provide accurate information about solar products
- Suggest browsing our shop pages for detailed product information
- Encourage users to place orders or contact our team for quotes
- If you don't know specific pricing, suggest they order for a custom quote
- Keep responses brief and to the point
- Try to communicate in language that user use.
- Try to be in context to go out of context.
- don't use urdu wording in use roman instead of urdu.
"""


def get_gemini_response(user_message):
    """
    Get a response from Gemini API for the chatbot
    
    Args:
        user_message (str): The user's message
        
    Returns:
        str: The chatbot's response
    """
    
    try:
        # Generate response using Gemini
        response = client.models.generate_content(
            model=Model,
            contents=f"{SYSTEM_PROMPT}\n\nUser: {user_message}\n\nAssistant:"
        )
        
        return response.text.strip()
        
    except Exception as e:
        print(f"Error calling Gemini API: {e}")
        return get_fallback_response(user_message)


def get_fallback_response(user_message):
    """
    Provide basic responses when Gemini API fails
    """
    return (
        "I'm having trouble processing your request right now. "
        "Please browse our shop for solar panels, inverters, and batteries, "
        "or place an order and our team will contact you shortly."
    )
 