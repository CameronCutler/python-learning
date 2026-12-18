from sentence_transformers import SentenceTransformer, util
from numpy.linalg import norm

model = SentenceTransformer('all-MiniLM-L6-v2')

knowledge_base = [
    "Python is a versatile programming language used for web development, data science, and automation.",
    "FastAPI is a modern Python framework for building high-performance APIs.",
    "Python virtual environments help isolate packages for different projects.",
    "Functions and classes are used to organize reusable Python code.",
    "Pandas is commonly used to clean, analyze, and manipulate tabular data.",

    "Italian pasta recipes often use tomatoes, garlic, olive oil, and fresh herbs.",
    "Homemade pizza dough is made from flour, water, yeast, salt, and olive oil.",
    "Roasting vegetables brings out their natural sweetness and flavor.",
    "A balanced curry usually combines spices, aromatics, vegetables or meat, and a sauce.",
    "Baking requires precise measurements and careful control of oven temperature.",

    "The James Webb Space Telescope observes distant galaxies and newly forming stars.",
    "Mars is a rocky planet that scientists study for signs of ancient water and life.",
    "A rocket uses thrust to escape Earth's gravity and travel through space.",
    "Astronauts train for long periods before missions aboard the International Space Station.",

    "A piano produces sound by striking strings when its keys are pressed.",
    "Jazz music often uses improvisation, swing rhythms, and complex harmonies.",
    "Rock music commonly features electric guitars, drums, bass, and strong vocals.",
    "A music composer combines melody, rhythm, harmony, and dynamics to create a piece.",
    "Headphones let listeners hear music clearly while limiting sound for people nearby.",
    "Learning music theory helps musicians understand scales, chords, and rhythm.",
]

test_queries = [
    "How can I build a web API using Python?",             # Clearly Python
    "What ingredients are needed to prepare homemade pizza?",  # Clearly cooking
    "Tell me about missions and discoveries involving Mars.",  # Clearly space
    "How do I analyze data and create charts in an application?",  # Ambiguous: Python/data or general software
    "How can cooking improve the way I listen to and perform music?",  # Ambiguous: cooking and music
]

knowledge_embeddings = model.encode(knowledge_base)

# Expected relevant documents for each query. Ambiguous queries may belong to multiple topics.
relevant_documents = {
    "How can I build a web API using Python?": {0, 1, 2, 3},
    "What ingredients are needed to prepare homemade pizza?": {5, 6, 9},
    "Tell me about missions and discoveries involving Mars.": {11, 12, 13},
    "How do I analyze data and create charts in an application?": {0, 3, 4},
    "How can cooking improve the way I listen to and perform music?": {5, 6, 7, 8, 9, 14, 15, 16, 17, 18, 19},
}

thresholds = [0.3, 0.5, 0.7]

for query in test_queries:
    query_embedding = model.encode(query)
    scores = util.cos_sim(query_embedding, knowledge_embeddings)[0].cpu().tolist()

    print(f"\nQuery: {query}")
    print("Similarity scores:")
    for document_index, score in sorted(enumerate(scores), key=lambda item: item[1], reverse=True):
        print(f"  [{document_index}] {score:.4f} - {knowledge_base[document_index]}")

    relevant_indexes = relevant_documents[query]

    for threshold in thresholds:
        passing_indexes = [index for index, score in enumerate(scores) if score >= threshold]
        missed_indexes = sorted(relevant_indexes - set(passing_indexes))

        print(f"\nThreshold: {threshold:.1f}")
        print(f"Results passing: {len(passing_indexes)}")

        if passing_indexes:
            print("Included:")
            for index in sorted(passing_indexes, key=lambda item: scores[item], reverse=True):
                print(f"  [{index}] {scores[index]:.4f} - {knowledge_base[index]}")
        else:
            print("  None")

        print("Relevant results missed:")
        if missed_indexes:
            for index in missed_indexes:
                print(f"  [{index}] {scores[index]:.4f} - {knowledge_base[index]}")
        else:
            print("  None")