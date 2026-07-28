# 🛡️ AI Social Engineering Detector

## Project Overview
This project is an **Offline Rule-Based Expert System** designed to detect Social Engineering attempts in text messages. 
Unlike typical modern AI projects, this application **does not use Machine Learning**. Instead, it demonstrates foundational AI concepts including Knowledge Representation, Logical Inference, Forward Chaining, and Natural Language Processing (NLP).

## 🧠 AI Concepts Used
1. **Knowledge Representation**: Implemented as a Knowledge Base (`knowledge.py`) categorizing indicators like urgency, fear, authority, and credential requests.
2. **Natural Language Processing (NLP)**: Basic preprocessing (`preprocessing.py`) to tokenize text, normalize whitespace, lowercase, and extract structured data (URLs, Emails).
3. **Rule-Based Expert System**: A set of logical rules (`rules.py`) designed to interpret facts and detect scams.
4. **Forward Chaining Inference**: The reasoning engine (`detector.py`) iteratively applies rules to known facts to deduce new facts until a conclusion is reached.

## 📂 Folder Structure
```text
SocialEngineeringDetector/
│── app.py                 # Streamlit User Interface
│── detector.py            # Core engine and orchestration
│── preprocessing.py       # Basic NLP text processing
│── knowledge.py           # Knowledge base definitions
│── rules.py               # Logical inference rules
│── sample_messages.py     # 30+ built-in test messages
│── utils.py               # Fact extraction utilities
│── requirements.txt       # Project dependencies
│── README.md              # Documentation
```

## 🚀 Installation & Setup

This project requires Python 3.8+ and runs completely offline.

1. **Clone or Extract the Project**
2. **Create a Virtual Environment**
   ```bash
   python -m venv venv
   ```
3. **Activate the Virtual Environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```
4. **Install Requirements**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 How to Run
Once the virtual environment is activated and dependencies are installed, run:
```bash
streamlit run app.py
```
The application will launch in your default web browser.

## ⚠️ Limitations
- **No Contextual Understanding**: As a rule-based system, it lacks the deep contextual understanding of Large Language Models or Neural Networks.
- **Rigid Matching**: Relies on specific keywords and patterns. Attackers can bypass it by using synonyms not present in the Knowledge Base.
- **False Positives**: Highly urgent legitimate messages (e.g., from an actual IT admin) may be flagged as suspicious.

## 🔮 Future Scope
- Expand the Knowledge Base with more comprehensive ontologies (e.g., WordNet).
- Implement fuzzy matching or Levenshtein distance to detect obfuscated keywords (e.g., "p@ssword").
- Add Support for analyzing email headers and metadata alongside body text.
