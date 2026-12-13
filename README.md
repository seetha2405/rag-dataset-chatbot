# RAG-Based Dataset Chatbot

A chatbot that answers college questions strictly from `data/college_faq.csv`.

## Features
- Cleans missing and duplicate records
- Semantic search with Sentence Transformers (all-MiniLM-L6-v2) and FAISS
- Similarity threshold plus a strict prompt to refuse unsupported questions
- Streamlit chat with history, source rows and similarity scores

## Architecture
Question -> Embedding -> FAISS -> Top-k records -> Threshold -> LLM (Groq, openai/gpt-oss-20b) -> Answer -> Streamlit

## Tech stack
Python, Pandas, Sentence Transformers, FAISS, Groq API, Streamlit

## Setup
1. `python -m venv venv`
2. Windows: `venv\Scripts\activate`  |  Mac/Linux: `source venv/bin/activate`
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and set `GROQ_API_KEY` (from console.groq.com)
5. `streamlit run app.py`
6. Test report: `python evaluate.py`

## Sample questions
| Question | Expected behaviour |
|---|---|
| What courses are available? | Lists B.Tech, MBA, MCA |
| Does the institution help students find jobs? | Describes placement support |
| What is the hostel fee? | "I could not find this information in the provided dataset." |

## Dataset note
The dataset is a small sample written for this assignment. It describes a fictional college.

## Limitations
No follow-up memory: each question is searched on its own.
