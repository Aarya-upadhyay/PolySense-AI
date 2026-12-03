
import ollama


def generate_embedding(text):

    response = ollama.embed(
        model="nomic-embed-text",
        input=text
    )

    return response["embeddings"][0]


if __name__ == "__main__":

    sample_text = "Health insurance provides hospitalization coverage."

    embedding = generate_embedding(sample_text)

    print("Embedding generated successfully!")
    print("Embedding dimensions:", len(embedding))
    print("First 10 values:", embedding[:10])
