from dotenv import load_dotenv

load_dotenv()

from graph.graph import app

if __name__ == "__main__":
    print("Hello from Adaptive RAG!")
    print(app.invoke(input={"question": "How to make a pizza?"}))
