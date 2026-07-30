from app.models.chat_message import ChatMessage


class MemoryService:

    def __init__(self):

        self.history: list[ChatMessage] = []

    def add_user_message(
        self,
        question: str,
    ):

        self.history.append(

            ChatMessage(

                role="user",

                content=question,
            )

        )

    def add_assistant_message(
        self,
        answer: str,
    ):

        self.history.append(

            ChatMessage(

                role="assistant",

                content=answer,
            )

        )

    def get_history(
        self,
        max_turns: int = 5,
    ) -> str:

        messages = self.history[-max_turns * 2:]

        conversation = ""

        for message in messages:

            conversation += (

                f"{message.role}: "

                f"{message.content}\n"

            )

        return conversation

    def clear(self):

        self.history.clear()