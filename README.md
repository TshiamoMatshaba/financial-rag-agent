\# 📊 Financial Earnings RAG Agent



> An enterprise-grade \*\*Agentic Retrieval-Augmented Generation (RAG)\*\* application that lets users query 270+ page financial annual reports in natural language — with strict hallucination guardrails, page-level citations, and a live web-search fallback.



\[!\[Streamlit App](https://static.streamlit.io/badges/streamlit\_badge\_black\_white.svg)](https://financial-rag-agent.streamlit.app/)

\[!\[Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python\&logoColor=white)](https://www.python.org/)

\[!\[LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain\&logoColor=white)](https://www.langchain.com/)

\[!\[Groq](https://img.shields.io/badge/Groq-Llama--3-F55036)](https://groq.com/)

\[!\[FAISS](https://img.shields.io/badge/Vector%20DB-FAISS-0467DF)](https://github.com/facebookresearch/faiss)

\[!\[License](https://img.shields.io/badge/License-MIT-green)](LICENSE)



\---



\## 🚀 Live Demo



👉 \*\*\[Try the live app on Streamlit Cloud](https://financial-rag-agent.streamlit.app/)\*\*



Upload a financial report (e.g., the 270-page \*Standard Bank Group 2025 Annual Financial Statements\*) and ask questions like:



\- \*"What is the total income and headline earnings per share?"\*

\- \*"What are the main strategic priorities mentioned by the CEO?"\*

\- \*"Who is the current CEO of Standard Bank?"\* → triggers \*\*live web search fallback\*\*

\- \*"What is the recipe for a chocolate cake?"\* → triggers \*\*hallucination guardrail\*\* ✅



\---



\## 🧠 The Problem



Financial analysts and traders spend hours manually combing through 200+ page annual reports to extract key metrics (revenue, EPS, risk factors, executive commentary). Standard LLMs cannot solve this reliably because:



1\. \*\*Context Window Limits\*\* — A 270-page PDF exceeds what an LLM can read at once.

2\. \*\*Hallucinations\*\* — LLMs confidently fabricate numbers when they don't know the answer.

3\. \*\*Stale Knowledge\*\* — A static PDF cannot answer \*"What is today's share price?"\*



\## 💡 The Solution



This app implements a \*\*Hybrid Agentic RAG architecture\*\* that:



| Challenge | Solution |

| :--- | :--- |

| 270+ page PDFs | \*\*Memory-safe ingestion\*\* with `PyMuPDF4LLM` preserving tables as Markdown |

| LLM hallucinations | \*\*Strict grounding prompt\*\* forcing the LLM to refuse if the answer isn't in the retrieved context |

| Stale data | \*\*Web-search fallback\*\* via DuckDuckGo when the PDF doesn't contain the answer |

| Slow inference | \*\*Groq LPU acceleration\*\* — sub-second responses powered by Llama-3 |

| Semantic retrieval | \*\*FAISS vector database\*\* with `all-MiniLM-L6-v2` embeddings |

| Source traceability | \*\*Page-level citations\*\* returned with every PDF answer |



\---



\## 🏗️ Architecture

┌─────────────────────────────────────────────────────────────────┐

│ USER (Streamlit UI) │

│ Uploads PDF • Asks Questions │

└──────────────────────────────┬──────────────────────────────────┘

│

▼

┌─────────────────────────────────────────────────────────────────┐

│ INGESTION PIPELINE │

│ PyMuPDF4LLM → Markdown extraction (tables preserved) │

│ ↓ │

│ RecursiveCharacterTextSplitter (1000 chars, 200 overlap) │

│ ↓ │

│ HuggingFace Embeddings (all-MiniLM-L6-v2) │

│ ↓ │

│ FAISS Vector Store (in-memory semantic search index) │

└──────────────────────────────┬──────────────────────────────────┘

│

▼

┌─────────────────────────────────────────────────────────────────┐

│ AGENTIC RETRIEVAL │

│ Similarity search (top-k=5 chunks) → Build grounded prompt │

│ ↓ │

│ Groq Llama-3 inference │

│ ↓ │

│ ┌──────────────┐ "I cannot find this" ┌──────────────────┐ │

│ │ PDF Answer │ ←───────────────────── │ Guardrail Check │ │

│ │ + Page Cite │ └────────┬─────────┘ │

│ └──────────────┘ │ YES │

│ ▼ │

│ ┌──────────────────────┐ │

│ │ DuckDuckGo Web Search│ │

│ │ → LLM Synthesis │ │

│ └──────────────────────┘ │

└─────────────────────────────────────────────────────────────────┘



\---



\## 🛠️ Tech Stack



| Layer | Technology | Why |

| :--- | :--- | :--- |

| \*\*LLM\*\* | Groq API (`openai/gpt-oss-120b`) | Ultra-fast inference for sub-second UX |

| \*\*Orchestration\*\* | LangChain Core | Modular prompt + retriever composition |

| \*\*Vector DB\*\* | FAISS (CPU) | Fast, free, in-memory semantic search |

| \*\*Embeddings\*\* | `all-MiniLM-L6-v2` (HuggingFace) | Lightweight, high-quality embeddings |

| \*\*PDF Parser\*\* | PyMuPDF4LLM | Memory-safe extraction; preserves tables as Markdown |

| \*\*Web Search\*\* | DuckDuckGo (`ddgs`) | Free, no API key needed |

| \*\*Frontend\*\* | Streamlit | Rapid interactive deployment |

| \*\*Deployment\*\* | Streamlit Cloud | Free hosting with Secrets management |



\---



\## ⚙️ How It Works (Step by Step)



1\. \*\*User uploads a PDF\*\* (e.g., a 271-page annual financial statement).

2\. \*\*PyMuPDF4LLM\*\* extracts each page as Markdown — preserving table structure (`| Revenue | 2025 | 2024 |`).

3\. Text is \*\*chunked\*\* into 1,000-character pieces with 200-character overlap.

4\. Chunks are \*\*embedded\*\* and stored in \*\*FAISS\*\* for semantic retrieval.

5\. User's question is embedded and used to \*\*retrieve the top 5 most relevant chunks\*\*.

6\. A \*\*strict grounded prompt\*\* instructs the LLM to answer \*only\* from the retrieved context, or say \*"I cannot find this in the provided document."\*

7\. If the guardrail triggers, the app falls back to \*\*DuckDuckGo web search\*\* and synthesizes an answer from live results.

8\. The answer is returned with a \*\*page citation\*\* (for PDF answers).



\---



\## 🚀 How to Run Locally



\### Prerequisites

\- Python 3.10+

\- A free \[Groq API key](https://console.groq.com/)



\### Setup



```bash

\# 1. Clone the repository

git clone https://github.com/TshiamoMatshaba/financial-rag-agent.git

cd financial-rag-agent



\# 2. Create and activate a virtual environment

python -m venv venv

source venv/Scripts/activate      # Windows (Git Bash)

\# source venv/bin/activate         # macOS / Linux



\# 3. Install dependencies

pip install -r requirements.txt



\# 4. Set your Groq API key

export GROQ\_API\_KEY="gsk\_your\_key\_here"



\# 5. Run the app

streamlit run app.py

## 🔐 Security & Deployment Notes

- **Never commit API keys.** The repo uses Streamlit Cloud's **Secrets Manager** for the `GROQ_API_KEY`.
- **GitHub Push Protection** blocked an early commit containing a hardcoded key — the repo now follows secret-scanning best practices.
- `.gitignore` excludes `data/`, `*.pdf`, `*.ipynb`, and `.env`.

---

## 🧗 Challenges & What I Learned

| Challenge | What Happened | How I Fixed It |
| :--- | :--- | :--- |
| **RAM Out-of-Memory with Docling** | Docling's layout model crashed at ~3 GB RAM on a 270-page PDF | Switched to `PyMuPDF4LLM` — memory-safe, fast, and preserves tables as Markdown |
| **Gemini / HF serverless latency** | Downloaded 3 GB models and hit `StopIteration` errors with HF Inference API | Migrated to **Groq LPU inference** — 10x faster, free tier |
| **LLM hallucinations** | Model confidently invented EPS numbers | Added a strict grounding prompt + a guardrail check that routes unanswered queries to web search |
| **GitHub Secret Scanning** | Push blocked due to a hardcoded Groq key | Amended the commit, moved key to Streamlit Secrets, cleaned notebook files |
| **Wrong terminology** | Standard Bank uses *"Headline Earnings"* not *"EPS"* | Tuned the retrieval query and increased `k` to 5 for broader context |

---

## 📈 Results

- **271 pages** of financial statements ingested without crashing
- **1,595 chunks** indexed in FAISS
- Correctly extracts **"Total income: R49 207 million"** and **"Headline EPS: 3 025.7 cents"** from the Standard Bank 2025 report, cited to the exact page
- Successfully triggers **live web search** for questions about current CEOs and market data
- Successfully **refuses to hallucinate** on out-of-scope questions

---

## 🔮 Future Improvements

- [ ] **Hybrid retrieval** (BM25 + FAISS) for better numeric/table recall
- [ ] **Cross-encoder reranking** for higher precision on retrieved chunks
- [ ] **Multi-document RAG** — compare 3 companies' annual reports side-by-side
- [ ] **Conversational memory** — follow-up questions with `ConversationBufferMemory`
- [ ] **Persistent vector store** — save FAISS index to disk to avoid re-embedding on every upload
- [ ] **Evaluation harness** — golden Q&A set with Faithfulness / Context Recall metrics (RAGAS)

---

## 👤 Author

**Tshiamo Matshaba**

Data Scientist & AI Engineer | MSc Financial Engineering Candidate @ WQU

- 🌐 [Portfolio](https://TshiamoMatshaba.github.io/)
- 💼 [LinkedIn](https://linkedin.com/in/tshiamo-matshaba)
- 🐙 [GitHub](https://github.com/TshiamoMatshaba)
- 📧 tshiamomjakes@gmail.com

---

## 📄 License

This project is licensed under the MIT License — feel free to fork, learn, and build on it.

---

> *Built with Python, LangChain, Groq, FAISS, and a lot of coffee ☕*

