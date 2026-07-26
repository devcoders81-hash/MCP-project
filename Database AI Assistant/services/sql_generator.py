from llm.groq_client import client
from prompts.sql_prompt import SQL_GENERATION_PROMPT


def generate_sql(question: str, schema: str):

    prompt = SQL_GENERATION_PROMPT.format(
        schema=schema,
        question=question
    )

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0

    )

    sql = response.choices[0].message.content.strip()

    return sql