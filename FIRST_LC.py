from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

def main():

    print(demosimple.__doc__)
    demosimple()

def demosimple():
    """
    This funtion demostrats a simple use of LC 

    """
    prompt = ChatPromptTemplate.from_template("Tell me a few achievements of {name}")

    #model = ChatOpenAI(model_name="gpt-3.5-turbo", openai_api_key = os.getenv("OPENAI_API_KEY"), temperature=0.5)
    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=os.getenv("GOOGLE_API_KEY"), temperature=0.5)

    chain = prompt | model

    print(chain.invoke({"name": "ISRO"}).content)

if __name__ == "__main__":
    main()


