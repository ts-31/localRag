# AmbedkarGPT -- Simple CLI Q&A System

A minimal command‑line Question--Answer system built using LangChain &
Mistral (Ollama).\
It loads a speech, splits text, indexes it, and answers questions based
only on that content.

## 🚀 Steps to Run

### 1. Clone the Repository

``` bash
git clone https://github.com/ts-31/LocalRag
cd LocalRag
```

### 2. Create & Activate Virtual Environment

``` bash
python -m venv .venv
source .venv/bin/activate      # Mac/Linux
.venv\Scripts\activate       # Windows
```

### 3. Install Requirements

``` bash
pip install -r requirements.txt
```

### 4. Make Sure Ollama Is Running

Download Ollama → https://ollama.com\
Then pull Mistral:

``` bash
ollama run mistral
```

### 5. Run the Q&A System

``` bash
python main.py
```

Ask any question based on **speech.txt** content.

## Example Questions

- **Who is the real enemy?**
- **What's the problem with the caste system?**

### ❓ Out-of-Context Questions (Not answerable from the speech)
- How do modern educators respond to this viewpoint today?
- When was this speech originally delivered?
