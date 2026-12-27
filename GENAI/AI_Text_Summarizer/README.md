
# AI Text Summarizer

A beginner-friendly Python command-line application developed as part of Week 1 of the SkillMe Generative AI Internship.

This application uses Google's Gemini API to read text files and generate concise summaries in three bullet points.

## Features

- Summarizes `.txt` files using Google Gemini.
- Generates three concise bullet-point summaries.
- Secure API key management using environment variables.
- Uses `python-dotenv` to load environment variables.
- Handles missing files, empty files, and API errors.
- Supports multiple file inputs in one session.
- Supports short, medium, and long summary lengths.
- Exits cleanly when the user types `quit`.

## Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv
- Visual Studio Code

## Requirements

- Python 3.10 or later
- Google Gemini API key
- Internet connection

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/BELLAPAKONDASUPREETHSAI/SKILLME.git
cd SKILLME/GENAI/AI_Text_Summarizer
```

### 2. Create a virtual environment

```powershell
python -m venv .supreeth
.\.supreeth\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never share your actual API key.

## Run the Application

```bash
python main.py
```

Enter the path of a `.txt` file when prompted.

Type `quit` to exit the application.

## Example

```text
AI TEXT SUMMARIZER

Enter file path: sample.txt

Generating summary...

===== SUMMARY =====
- Artificial Intelligence is transforming industries.
- Generative AI can understand and summarize information.
- Responsible AI requires privacy, security and accuracy.
===================

Enter file path: quit

Thank you for using AI Text Summarizer!
```

*Example output is illustrative; actual summaries depend on the input text and model response.*

## Security

- API keys are stored in the `.env` file.
- `.env` is excluded from Git using `.gitignore`.
- Never upload API keys or other sensitive credentials to GitHub.

## Internship

**Program:** SkillMe Generative AI Internship

**Milestone:** Week 1 - Your First LLM API Call

**Project:** AI Text Summarizer

---

Developed as a beginner project while learning Generative AI and Python.
