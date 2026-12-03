import os

from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file


def main():
    print("Hello from langchain-prj1!")
    print("OPENAI_API_KEY:", os.environ.get("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
