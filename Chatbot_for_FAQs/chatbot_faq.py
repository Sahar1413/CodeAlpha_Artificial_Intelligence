
## 📁 `Chatbot_for_FAQs/`
### 🤖 `chatbot_faq.py`
#!/usr/bin/env python3
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQs from file
with open("faqs.json", "r") as f:
    faqs = json.load(f)

questions = list(faqs.keys())
answers = list(faqs.values())

# TF-IDF model
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

def chatbot_response(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)
    idx = similarity.argmax()
    return answers[idx]

print("💬 CodeAlpha FAQ Chatbot (type 'exit' to quit)")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye! 👋")
        break
    response = chatbot_response(user_input)
    print("Chatbot:", response)
