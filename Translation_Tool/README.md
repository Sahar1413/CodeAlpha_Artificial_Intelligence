# 🌐 Language Translation Tool

## 🎯 Objective
A simple **Language Translation Tool** that translates text between languages using the **Google Translator API** (via `deep-translator`) and provides an optional **text-to-speech** feature.

---

## ⚙️ Tools and Libraries
- Python 🐍  
- `tkinter` → GUI interface  
- `deep-translator` → Translation API  
- `gTTS` → Speech synthesis (optional)

---

## 🧠 How It Works
1. User enters text in the input box.  
2. Selects source and target languages (e.g., `en` → `fr`).  
3. Clicks **Translate** → the translated text appears below.  
4. (Optional) Click **Speak Translation** to hear the translated text.

---

## ▶️ Run the App
```bash
pip install -r requirements.txt
python3 translation_tool.py
