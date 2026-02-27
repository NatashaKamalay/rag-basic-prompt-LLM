# Basic LLM Prompting using LangChain & Gemini

##  Overview
This project demonstrates a simple LangChain pipeline using a prompt template and Google Gemini (gemini-2.5-flash).

It shows how a dynamic input variable is injected into a prompt and passed to an LLM to generate structured responses.

This is a foundational step before building full Retrieval-Augmented Generation (RAG) systems.


##  Tech Stack
- Python
- LangChain
- Google Gemini (gemini-2.5-flash)
- dotenv (.env for API key management)


##  What This Project Does

1. Creates a prompt template:
   "Tell me a few achievements of {name}"

2. Accepts dynamic input
3. Sends the formatted prompt to Gemini
4. Prints the generated response


##  How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Create a `.env` file and add:
   GOOGLE_API_KEY=your_api_key_here

3. Run:
   python FIRST_LC.py


##  Learning Outcome
- Understanding LangChain prompt templates
- Integrating Google Gemini with LangChain
- Managing API keys securely using environment variables
- Building foundation for RAG systems
