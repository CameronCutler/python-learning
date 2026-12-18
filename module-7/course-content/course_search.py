from sentence_transformers import SentenceTransformer, util

learned_sentences = [
    "Python variables store values that can be used and changed throughout a program.",
    "Python uses indentation to define the scope of functions, loops, and conditional statements.",
    "Lists are ordered, mutable collections used to store multiple values.",
    "Functions organize reusable code and can accept arguments and return values.",
    "Loops allow programs to repeat operations efficiently across collections or conditions.",
    "Conditional statements let programs make decisions based on whether expressions are true or false.",
    "Dictionaries store related data as key-value pairs.",
    "Modules and packages help organize code into reusable and maintainable components.",
    "FastAPI makes it possible to build typed HTTP APIs with automatic request validation.",
    "Streamlit provides a straightforward framework for creating interactive Python dashboards.",
    "Environment variables allow applications to access configuration and secrets without hardcoding them.",
    "Git tracks file changes and helps developers review, manage, and collaborate on code.",
    "Take my cat for a walk. I like to rub its fur.",
    "We need to finish this project quickly."]

model = SentenceTransformer('all-MiniLM-L6-v2')
learned_embeddings = model.encode(learned_sentences, convert_to_tensor=True)

# Interactive semantic search loop
while True:
    query = input("Enter a search query (or 'quit' to stop): ").strip()
    if query.lower() == "quit":
        break

    if not query:
        print("Please enter a query.")
        continue

    # Encode the query using the same model
    query_embedding = model.encode(query, convert_to_tensor=True)

    # Compute cosine similarities with the learned embeddings
    similarity_scores = util.cos_sim(query_embedding, learned_embeddings)[0]
    top_scores = similarity_scores.topk(k=3)

    # Print the top 3 most similar learned sentences
    print("\nTop 3 most similar sentences:")
    for score, index in zip(top_scores.values, top_scores.indices):
        print(f"{learned_sentences[index.item()]} (score: {score.item():.4f})")
