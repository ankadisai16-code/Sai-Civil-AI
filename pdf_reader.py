import ollama
from pypdf import PdfReader

reader = PdfReader("sample.pdf")

full_text = ""

for i in range(len(reader.pages)):
    text = reader.pages[i].extract_text()
    full_text = full_text + text + "\n"

print("Total pages:", len(reader.pages))
print("Total characters:", len(full_text))
print("Total words:", len(full_text.split()))

print(full_text)
chunk_size = 300
overlap = 100
chunks = []

for i in range(0, len(full_text), chunk_size - overlap):
    chunk = full_text[i:i + chunk_size]
    chunks.append(chunk)

print("Total chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0])
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)

print("Embeddings generated successfully")
print("Embedding shape:", embeddings.shape)

print("First embedding:")
print(embeddings[0])
from sklearn.metrics.pairwise import cosine_similarity

while True:
    question = input("\nAsk a question (or type exit): ")

    if question.lower() == "exit":
        print("Thank you for using Sai Civil AI")
        break

    question_embedding = model.encode([question])

    scores = cosine_similarity(question_embedding, embeddings)[0]

    best_index = scores.argmax()

    

    print("Similarity score:", scores[best_index])
    print("Similarity score:", scores[best_index])

    context = chunks[best_index]

    prompt = f"""
    You are Sai Civil AI, a construction assistant.
    Answer only using the provided context.
    If the answer is not available, say information not found.

    Context: {context}

    Question: {question}
    """

    response = ollama.chat(
        model="qwen2.5:1.5b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    print("\nSai Civil AI:")
    print(response["message"]["content"])
