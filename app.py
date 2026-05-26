from dotenv import load_dotenv
load_dotenv()

from flask import Flask, render_template, request, jsonify
from src.helper import download_hugging_face_embeddings
from src.prompt import custom_prompt_template

from langchain.prompts import PromptTemplate
from langchain_pinecone import PineconeVectorStore
from langchain.chains import RetrievalQA

from transformers import pipeline
from langchain_huggingface import HuggingFacePipeline

import os

load_dotenv()

app = Flask(__name__)

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

INDEX_NAME = "medical-chatbot"

embeddings = download_hugging_face_embeddings()

docsearch = PineconeVectorStore.from_existing_index(
    index_name=INDEX_NAME,
    embedding=embeddings
)

retriever = docsearch.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

custom_prompt_template = """
Use the following medical context to answer the user's question.

Give a clear and short medical explanation.

Context:
{context}

Question:
{question}

Answer:
"""

PROMPT = PromptTemplate(
    template=custom_prompt_template,
    input_variables=["context", "question"]
)

pipe = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    max_new_tokens=256
)

llm = HuggingFacePipeline(pipeline=pipe)

qa = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    return_source_documents=True,
    chain_type_kwargs={"prompt": PROMPT}
)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def chat():
    msg = request.form["msg"]

    try:
        response = qa.invoke({"query": msg})

        answer = response["result"]

        print(answer)

        return str(answer)

    except Exception as e:
        print("ERROR:", e)

        return str(e)


if __name__ == "__main__":
    app.run(debug=True)