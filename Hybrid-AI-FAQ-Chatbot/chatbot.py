import json
import re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ dataset
file_path = Path(__file__).parent / "faqs.json"

with open(file_path, "r", encoding="utf-8") as file:
    faqs = json.load(file)


# Text preprocessing
def normalize(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    return " ".join(text.split())


# Alternative questions
aliases = {
    "hello": [
        "hi", "hey", "good morning", "good evening"
    ],
    "what is your name": [
        "who are you", "your name"
    ],
    "what can you do": [
        "help", "features", "how can you help me"
    ],
    "how do i create an account": [
        "register", "sign up", "create account"
    ],
    "how can i reset my password": [
        "forgot password", "reset password",
        "change password", "forgot my password"
    ],
    "how do i contact customer support": [
        "contact support", "customer care",
        "help desk", "support team"
    ],
    "is this service free": [
        "is it free", "pricing", "service cost"
    ],
    "what are your working hours": [
        "opening hours", "availability",
        "are you available"
    ],
    "how do i update my profile": [
        "edit profile", "update account"
    ],
    "what is artificial intelligence": [
        "ai", "what is ai", "explain ai"
    ],
    "what is machine learning": [
        "ml", "what is ml", "explain machine learning"
    ],
    "what is python": [
        "python", "explain python", "define python"
    ],
    "what is nlp": [
        "nlp", "natural language processing"
    ],
    "thank you": [
        "thanks", "thankyou", "thank you so much"
    ],
    "goodbye": [
        "bye", "see you", "good night"
    ]
}


# Prepare FAQ dataset
questions = []
answers = []
exact_matches = {}

for faq in faqs:
    question = normalize(faq["question"])
    answer = faq["answer"]

    variations = [question] + aliases.get(question, [])

    for variation in variations:
        variation = normalize(variation)

        questions.append(variation)
        answers.append(answer)
        exact_matches[variation] = answer


# TF-IDF vectorization
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2)
)

question_vectors = vectorizer.fit_transform(questions)


# Hybrid chatbot response
def get_response(user_input):

    message = normalize(user_input)

    if not message:
        return "Please enter a valid question."

    # Priority 1: Exact FAQ matching
    if message in exact_matches:
        print("Response source: FAQ")
        return exact_matches[message]

    # Priority 2: Cosine similarity
    user_vector = vectorizer.transform([message])

    similarities = cosine_similarity(
        user_vector, question_vectors
    )[0]

    best_match = similarities.argmax()
    confidence = similarities[best_match]

    # Vocabulary coverage
    stop_words = vectorizer.get_stop_words() or set()

    tokens = [
        word for word in vectorizer.build_tokenizer()(message)
        if word not in stop_words
    ]

    known_words = sum(
        word in vectorizer.vocabulary_
        for word in tokens
    )

    coverage = known_words / len(tokens) if tokens else 0

    if confidence >= 0.45 and coverage >= 0.75:
        print("Response source: NLP FAQ")
        return answers[best_match]

    # Priority 3: Gemini AI
    print("Response source: Gemini AI")

    try:
        from gemini_ai import get_ai_response
        return get_ai_response(user_input)

    except Exception as e:
        print("AI Error:", type(e).__name__)
        return "Sorry, AI is temporarily unavailable."


# Terminal testing
if __name__ == "__main__":

    print("Hybrid AI FAQ Chatbot is running!")
    print("Type 'exit' to stop.\n")

    while True:

        user_input = input("You: ")

        if user_input.lower().strip() == "exit":
            print("Bot: Goodbye!")
            break

        print("Bot:", get_response(user_input))
