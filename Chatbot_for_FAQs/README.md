# 🤖 Chatbot for FAQs

## 🎯 Objective
A simple **NLP-based chatbot** that answers frequently asked questions (FAQs) using **TF-IDF vectorization** and **cosine similarity**.

---

## ⚙️ Tools and Libraries
- Python  
- `scikit-learn` → TF-IDF + similarity  
- `json` → FAQ dataset

---

## 🧠 How It Works
1. FAQs are stored in `faqs.json` (question → answer).  
2. The chatbot converts all questions into TF-IDF vectors.  
3. When the user asks something, it computes the cosine similarity and picks the most similar question.  
4. The matching answer is displayed.

---

## ▶️ Run the Chatbot
```bash
pip install -r requirements.txt
python3 chatbot_faq.py
