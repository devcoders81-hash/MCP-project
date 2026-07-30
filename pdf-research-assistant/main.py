from pathlib import Path

from app.services.pdf_service import PDFService
from app.services.research_service import ResearchService


def main():

    pdf = PDFService()

    pdf.ingest_pdf(
        Path("upload-file\\Fake-Resume.pdf")
    )

    research = ResearchService()

    while True:

        question = input("\nYou : ")

        if question.lower() == "exit":
            break

        print("\nAssistant:\n")

        for token in research.ask_stream(question):

            print(token, end="", flush=True)

        print()


if __name__ == "__main__":
    main()