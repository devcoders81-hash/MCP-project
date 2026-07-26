from groq import Groq

from config.Settings import settings


client = Groq(
    api_key=settings.GROQ_API_KEY
)