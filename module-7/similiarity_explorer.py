from sentence_transformers import SentenceTransformer, util
from numpy.linalg import norm

model = SentenceTransformer('all-MiniLM-L6-v2')

sentences = [
    "FastAPI helps build APIs in Python", 
    "Creating web services with Python frameworks.",
    "Python is a versatile programming language.",
    "Machine learning can be implemented using Python.",
    "Italian pasta recipes with tomato sauce.",
    "How to bake a pizza at home.",
    "SpaceX launches rockets to Mars."
    ]

embeddings = model.encode(sentences)

print("\n=== Similarity Matrix ===")

header = " " * 10 + " ".join([f"{i:<10}" for i in range(len(sentences))])
print(header)

for i in range(len(sentences)):
    row = f"{i:<10}"
    for j in range(len(sentences)):
        score = util.cos_sim(embeddings[i], embeddings[j]).item()
        row += f"{score:<10.4f}"
    print(row)

print("\n=== Best Match for New Queries ===")

queries = [
    "How to make pasta at home.",
    "Python web frameworks.",
    "Mars exploration missions.",
    "Cooking Italian food",
    "Space exploration missions",
    "How do I create an API endpoint?"
]

for query in queries:
    q_embed = model.encode(query)
    scores = util.cos_sim(q_embed, embeddings)[0]
    best_idx = int(scores.argmax().item())

    print(f"Query: '{query}'")
    print(f"Best Match: '{sentences[best_idx]}' with score {scores[best_idx]:.4f}\n")


pairs = [
    ("How to make pasta at home.", "Italian pasta recipes with tomato sauce."),
    ("Python web frameworks.", "FastAPI helps build APIs in Python"),
    ("Mars exploration missions.", "SpaceX launches rockets to Mars."),
    ("Cooking Italian food", "Italian pasta recipes with tomato sauce."),
    ("Space exploration missions", "SpaceX launches rockets to Mars."),
    ("How do I create an API endpoint?", "FastAPI helps build APIs in Python")
]

for a, b in pairs:
    a_embed = model.encode(a)
    b_embed = model.encode(b)
    cosine = util.cos_sim(a_embed, b_embed).item()
    euclidean = norm(a_embed - b_embed)

    print(f"Pair: ('{a}', '{b}') with cosine similarity {cosine:.4f} and Euclidean distance {euclidean:.4f}")