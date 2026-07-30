from groq import Groq

from app.config.Settings import settings


class QueryExpansionService:

    def __init__(self):

        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def expand(
        self,
        query: str,
    ) -> list[str]:

        prompt = f"""
Generate 3 different search queries
that could retrieve relevant information.

Return ONLY the queries.

One query per line.

Question

{query}
"""

        response = self.client.chat.completions.create(

            model=settings.GROQ_MODEL,

            temperature=0,

            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ]
        )

        text = response.choices[0].message.content

        queries = []

        for line in text.split("\n"):

            line = line.strip()

            if line:

                line = line.replace("-", "")

                line = line.replace("1.", "")

                line = line.replace("2.", "")

                line = line.replace("3.", "")

                queries.append(line.strip())

        queries.append(query)

        return list(dict.fromkeys(queries))