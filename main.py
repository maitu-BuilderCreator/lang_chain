from dotenv import load_dotenv

# from langchain_ollama import OllamaLLM
# import os
load_dotenv()
# llm = OllamaLLM(model="llama3.1:8b")


def main():
    print("Hello from Langchain Course")
    # print(os.environ.get("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
