
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv(Path(__file__).resolve().parent / ".env")

MODEL_NAME = "gemini-3.5-flash-lite"
LENGTH_INSTRUCTIONS = {
    "short": "Summarize in 1 concise sentence.",
    "medium": "Summarize in exactly 3 clear bullet points.",
    "long": "Summarize in 5 to 7 detailed bullet points.",
}


def summarize(text, length="medium"):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Check your .env file.")

    if length not in LENGTH_INSTRUCTIONS:
        raise ValueError("Length must be short, medium, or long.")

    client = genai.Client(api_key=api_key)

    prompt = f"{LENGTH_INSTRUCTIONS[length]} Keep the important information.\n\n{text}"

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("The model returned an empty response.")

    return response.text


def summarize_text_file(file_path, length="medium"):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read().strip()

        if not text:
            print("Error: The file is empty.")
            return False

        print("\nGenerating summary...\n")

        result = summarize(text, length)

        print("===== SUMMARY =====")
        print(result)
        print("===================\n")
        return True

    except FileNotFoundError:
        print("Error: File not found. Check the file path.")

    except errors.APIError as e:
        print(f"Gemini API error: {e}")

    except ValueError as e:
        print(f"Error: {e}")

    except (OSError, UnicodeDecodeError) as e:
        print(f"Could not read the file: {e}")

    except Exception as e:
        print(f"Unexpected error: {e}")

    return False


def main():
    print("================================")
    print("       AI TEXT SUMMARIZER")
    print("================================")
    print("Enter a .txt file path to summarize.")
    print("Type 'quit' to exit.\n")

    while True:
        try:
            file_path = input("Enter file path: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting AI Text Summarizer.")
            break

        if file_path.lower() == "quit":
            print("Thank you for using AI Text Summarizer!")
            break

        if not file_path.lower().endswith(".txt"):
            print("Please provide a .txt file.\n")
            continue

        length = input("Length (short/medium/long) [medium]: ").strip().lower() or "medium"
        if length not in LENGTH_INSTRUCTIONS:
            print("Please choose short, medium, or long.\n")
            continue

        summarize_text_file(file_path, length)


if __name__ == "__main__":
    main()
