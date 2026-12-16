
from sentence_transformers import SentenceTransformer

# Load a multilingual embedding model
print("Loading embedding model...")

model = SentenceTransformer(
    "intfloat/multilingual-e5-small"
)

# Spanish railway sentences
sentences = [
    "El tren llega con retraso.",
    "El servicio ferroviario presenta una demora.",
    "La estación de Barcelona está operativa."
]

# Convert sentences into vectors
embeddings = model.encode(
    [
        f"passage: {sentence}"
        for sentence in sentences
    ]
)

print("\nEmbedding completed!")

print("Number of sentences:", len(sentences))
print("Vector dimensions:", embeddings.shape)

print("\nFirst vector preview:")
print(embeddings[0][:10])
