from rag_pipeline import (
    load_document,
    split_into_chunks,
    create_vector_db,
    load_vector_db,
    retrieve_chunks,
    generate_answer,
)

print("Loading and indexing documents...")

docs = load_document()
chunks = split_into_chunks(docs)

vectordb, embeddings = create_vector_db(chunks)
db = load_vector_db(embeddings)

print("System is ready! Press Ctrl + C to exit.\n")

while True:
    try:
        query = input("Ask a question: ")

        results = retrieve_chunks(db, query, k=1)

        print("\nRetrieved Chunk:")
        for r in results:
            print(r.page_content)
            print("-" * 40)

        context = "\n\n".join([doc.page_content for doc in results])
        answer = generate_answer(context, query)

        print("\nFinal Answer:")
        print(answer)
        print("\n----------------------------------------\n")

    except KeyboardInterrupt:
        print("\n\nExiting. Goodbye!")
        break
