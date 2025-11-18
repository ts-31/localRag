from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama

def load_document(path="speech.txt"):
    loader = TextLoader(path)
    return loader.load()

def split_into_chunks(docs, chunk_size=300, chunk_overlap=50):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)

def create_vector_db(chunks, persist_dir="./chroma_db"):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_dir
    )

    return vectordb, embeddings

def load_vector_db(embeddings, persist_dir="./chroma_db"):
    return Chroma(
        persist_directory=persist_dir,
        embedding_function=embeddings
    )

def retrieve_chunks(db, query, k=1):
    return db.similarity_search(query, k=k)

def generate_answer(context, query):
    llm = ChatOllama(model="mistral")

    prompt = f"""
    You are a strict QA system. 
    Use ONLY the text in the context below to answer the question.

    RULES:
    - If the answer is not explicitly present in the context, respond with: "I don't know".
    - Do NOT guess or infer.
    - Do NOT add any extra information.
    - Do NOT mention the word 'context' or explain your reasoning.
    - Answer in one short, direct sentence.

    Context:
    {context}

    Question: {query}

    Final Answer:
    """

    response = llm.invoke(prompt)
    return response.content
