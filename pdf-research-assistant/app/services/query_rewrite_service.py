from groq import Groq

from app.config.Settings import settings


class QueryRewriteService:

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def rewrite(
        self,
        question: str,
        history: str,
    ) -> str:

        prompt = f"""
You are a query rewriting assistant.

Rewrite the user's latest question so that it becomes
a complete standalone search query.

Use the conversation history to resolve:

- pronouns
- references
- implicit subjects
- company names
- project names

Do NOT answer the question.

Only return the rewritten query.

Conversation

{history}

Question

{question}

Standalone Query:
"""

        response = self.client.chat.completions.create(

            model=settings.GROQ_MODEL,

            temperature=0,

            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        return response.choices[0].message.content.strip()