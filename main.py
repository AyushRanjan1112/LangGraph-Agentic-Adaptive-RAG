from dotenv import load_dotenv

load_dotenv()

from graph.graph import app

if __name__ == "__main__":
    print("Hello from Adaptive RAG!")
    # will run the graph with the input using websearch
    # print(app.invoke(input={"question": "How to make a pizza?"}))

    # will run the graph with the input using vectorstore
    print(app.invoke(input={"question": "What is agent memory?"}))
