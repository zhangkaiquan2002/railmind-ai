
from sentence_transformers import SentenceTransformer

print("Loading multilingual embedding model...")

model = SentenceTransformer(
    "intfloat/multilingual-e5-small"
)

sentences = [
    "El tren llega con retraso.",
    "El servicio ferroviario presenta una demora.",
    "La estación de Barcelona está operativa."
]

embeddings = model.encode(
    [
        f"passage: {sentence}"
        for sentence in sentences
    ]
)

print("\nEmbedding test completed!")

print("Number of sentences:", len(sentences))
print("Vector dimensions:", embeddings.shape)

print("\nFirst vector preview:")
print(embeddings[0][:10])
