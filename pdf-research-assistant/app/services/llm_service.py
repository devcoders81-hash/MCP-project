from groq import Groq

from app.config.Settings import settings


class LLMService:

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def generate(
            self,
            question: str,
            context: str,
            history: str,
    ) -> str:

        messages = self.build_prompt(
            question=question,
            context=context,
            history=history,
        )

        response = self.client.chat.completions.create(

            model=settings.GROQ_MODEL,

            messages=messages,

            temperature=0.2,

            max_tokens=1024,
        )

        return response.choices[0].message.content.strip()

    def generate_stream(
            self,
            question: str,
            context: str,
            history: str,
    ):

        messages = self.build_prompt(
            question=question,
            context=context,
            history=history,
        )

        stream = self.client.chat.completions.create(

            model=settings.GROQ_MODEL,

            messages=messages,

            temperature=0.2,

            max_tokens=1024,

            stream=True,
        )

        for chunk in stream:

            if not chunk.choices:
                continue

            delta = chunk.choices[0].delta

            if delta is None:
                continue

            token = delta.content

            if token:
                yield token

    @staticmethod
    def build_prompt(
            question: str,
            context: str,
            history: str,
    ):

        return [

            {
                "role": "system",
                "content": (
                    "You are an AI Research Assistant.\n\n"
                    "Answer ONLY using the provided context.\n"
                    "Use the conversation history when necessary.\n"
                    "If the answer is not available in the context, "
                    "reply exactly:\n"
                    "\"I couldn't find the answer in the provided document.\""
                )
            },

            {
                "role": "user",
                "content": f"""
Conversation History:

{history}

--------------------------------------------------

Context:

{context}

--------------------------------------------------

Question:

{question}

Answer:
"""
            }

        ]