# 🛡️ AI Social Engineering Detector - Complete Project Explanation

This document provides a comprehensive breakdown of how the AI Social Engineering Detector works, the logic behind it, the AI concepts utilized, and the technology stack chosen.

---

## 1. The Technology Stack & Streamlit

### Why this Tech Stack?
The project strictly avoids Machine Learning (no TensorFlow, PyTorch, or OpenAI) and relies solely on **Python** and its standard libraries (like `re` for regex). 
- **Why?** The goal of this project is to demonstrate **Symbolic AI** (also known as Classical or GOFAI - Good Old-Fashioned AI). Before Neural Networks became popular, AI relied on explicit logic, rules, and human-encoded knowledge. This stack forces us to build an AI that "reasons" rather than "guesses".

### What is Streamlit and Why Use It?
**Streamlit** is a Python library used to build interactive web applications for data science and AI projects almost instantly.
- **Why we used it:** Normally, building a web app requires writing HTML, CSS, JavaScript, and setting up a backend server (like Flask or Django). Streamlit allows us to write pure Python code (`st.title()`, `st.button()`) and automatically translates it into a beautiful, reactive web interface. It keeps the project minimal and offline while still looking professional.

---

## 2. Which AI Concepts Were Used? (Where & How)

This project is a classic **Expert System**—a branch of AI designed to emulate the decision-making ability of a human expert.

### A. Knowledge Representation (Symbolic AI)
- **Where it is used:** `knowledge.py`
- **How it is used:** AI needs to understand the world. We mapped human knowledge about scams into categorical data structures (dictionaries and sets). Instead of the AI learning what "urgent" means from a billion texts, we explicitly encode it under the concept of **"Urgency"**. 

### B. Natural Language Processing (NLP)
- **Where it is used:** `preprocessing.py`
- **How it is used:** NLP is how computers read human language. The system takes raw text, lowercases it, strips away messy punctuation, and splits it into individual "tokens" (words). It also uses **Regular Expressions (Regex)** to extract structural entities like URLs and Email addresses, transforming messy text into clean data.

### C. Rule-Based Expert System
- **Where it is used:** `rules.py`
- **How it is used:** An expert system uses IF-THEN heuristic rules to make decisions. For example: `IF (Urgency) AND (Credential Request) THEN (High Risk)`. This mimics how a human cybersecurity analyst evaluates a suspicious message.

### D. Logical Inference (Forward Chaining)
- **Where it is used:** `detector.py` (Inside the `while` loop in `analyze_message()`)
- **How it is used:** Forward Chaining is a data-driven reasoning method. It starts with known facts and applies rules to deduce *new* facts, repeating this loop until a final conclusion is reached. 
  - *Iteration 1:* System extracts `Authority` and `Fear`.
  - *Iteration 2:* Rule Engine sees these and deduces `Authority Scam`.
  - *Iteration 3:* Rule Engine sees `Authority Scam` and decides the overall text is a `Compounding Risk`.

---

## 3. Project Structure & File Roles

Here is exactly what each file does in the system:

1. **`app.py`:** The frontend web interface. It captures user input, sends it to the detector, and beautifully renders the output and risk scores.
2. **`preprocessing.py`:** The NLP cleaner. It handles the raw text, removes punctuation, and finds URLs/emails.
3. **`knowledge.py`:** The AI's "Brain" or database. It holds lists of words categorized by psychological manipulation tactics (Fear, Reward, Authority, etc.).
4. **`utils.py`:** The "Fact Extractor". It compares the cleaned text (from `preprocessing`) against the brain (`knowledge`) and spits out a list of True Facts (e.g., "This text contains Urgency").
5. **`rules.py`:** The "Logic Board". It contains the IF-THEN rules that look at the True Facts and combine them to detect specific scam types.
6. **`detector.py`:** The "Orchestrator". It ties everything together. It runs the Forward Chaining loop, calculates the final mathematical risk score, and determines the final prediction.
7. **`sample_messages.py`:** Just a dictionary of pre-written texts for easy testing.

---

## 4. The Complete Workflow (Step-by-Step Logic)

When a user pastes a message and clicks "Analyze", here is the exact workflow:

1. **Input:** User pastes: *"URGENT: Police warrant issued. Click link."*
2. **NLP Preprocessing:** Text is cleaned. Tokens: `['urgent', 'police', 'warrant', 'issued', 'click', 'link']`. URL detected? `False`.
3. **Fact Extraction:** `utils.py` matches tokens to `knowledge.py`.
   - 'urgent' $\rightarrow$ **Urgency**
   - 'police' $\rightarrow$ **Authority**
   - 'warrant' $\rightarrow$ **Fear**
   - 'click' $\rightarrow$ **Action**
4. **Forward Chaining (The Loop):**
   - *Pass 1:* `rules.py` sees `Authority` + `Fear` $\rightarrow$ Infers new fact: **Authority Scam**.
   - *Pass 2:* `rules.py` sees 3 core indicators $\rightarrow$ Infers new fact: **Compounding Risk**.
5. **Scoring:** `detector.py` calculates the weights of all these facts. (e.g., Authority(10) + Fear(10) + Authority Scam(25) + Compounding Risk(20) = **65% Risk Score**).
6. **Output:** Score > 55%, so the final prediction is **SOCIAL ENGINEERING DETECTED**.

---

## 5. What is the "Reasoning Engine" section in the Frontend?

In modern AI (like ChatGPT), neural networks act as a "Black Box"—you don't know *why* they made a decision. 

Because we built an Expert System, we can achieve **Explainable AI (XAI)**. The "Reasoning Engine" section in the frontend is designed to provide total transparency into the AI's "thought process".

It is divided into three parts:
- **Detected Indicators (Extracted Facts):** This shows you exactly what basic facts the NLP and Knowledge Base managed to pull out of the raw text (e.g., it noticed `Urgency` and `Link`).
- **Triggered Rules (Inference):** This shows you the exact IF-THEN combinations that fired during the Forward Chaining loop. It proves *why* the score went up (e.g., it shows that `Authority + Link -> Possible Phishing` triggered).
- **NLP Debug:** A raw look at how the computer tokenized the sentence before processing it.
