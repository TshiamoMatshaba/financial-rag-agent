import streamlit as st
import os
import pymupdf4llm
import hashlib
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_groq import ChatGroq

st.set_page_config(page_title="Financial AI Analyst", page_icon="📊", layout="wide")
st.title("📊 Financial AI Analyst Agent")
st.markdown("Upload a financial report. The AI will read it and answer your questions with strict guardrails.")

# --- SETUP API KEY ---
os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY_HERE"
@st.cache_resource(show_spinner=False)
def get_embeddings():
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

@st.cache_resource(show_spinner=False)
def get_llm():
    return ChatGroq(temperature=0.1, model_name="openai/gpt-oss-120b", max_tokens=4096)

@st.cache_resource(show_spinner=False)
def get_web_search():
    return DuckDuckGoSearchRun()

# --- PROCESSING (WITH HASHING FOR CACHE) ---
@st.cache_resource(show_spinner=False)
def process_pdf(file_hash, file_path):
    # 1. Extract
    page_chunks = pymupdf4llm.to_markdown(file_path, page_chunks=True)
    extracted_docs = []
    for i, page in enumerate(page_chunks):
        text = page.get("text", "")
        page_num = page.get("metadata", {}).get("page", i) + 1 
        if text.strip():
            extracted_docs.append(Document(page_content=text, metadata={"page_number": page_num}))
            
    # 2. Chunk
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(extracted_docs)
    
    # 3. Embed & Store
    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)
    return vectorstore

def ask_agent(question, vectorstore, llm, web_search):
    docs = vectorstore.similarity_search(question, k=5)
    context = "\n\n".join([doc.page_content for doc in docs])
    
    prompt = f"""
    You are a strict financial analyst. Use ONLY the following context to answer the question. 
    If you don't know the answer, just say exactly "I cannot find this in the provided document." Do NOT make up an answer.
    
    Context: {context}
    
    Question: {question}
    
    Helpful Answer:"""
    
    pdf_answer = llm.invoke(prompt).content
    
    if "cannot find" in pdf_answer.lower() or "not in the provided document" in pdf_answer.lower():
        try:
            web_results = web_search.run(question)
            final_prompt = f"Based ONLY on these web results, answer the question: {question}\n\nWeb Results: {web_results}"
            web_answer = llm.invoke(final_prompt).content
            return f"🌐 **Web Search Answer:**\n\n{web_answer}"
        except Exception:
            return "❌ Web search failed due to a network error."
    else:
        source_page = docs[0].metadata.get('page_number', 'Unknown')
        return f"📄 **Document Answer:**\n\n{pdf_answer}\n\n*(📍 Source: Page {source_page})*"

# --- UI ---
uploaded_file = st.file_uploader("Upload a Financial PDF", type="pdf")

if uploaded_file is not None:
    # Create a unique hash of the file to prevent re-processing if it's already in memory
    file_bytes = uploaded_file.getvalue()
    file_hash = hashlib.md5(file_bytes).hexdigest()
    file_path = os.path.join("data", "temp_report.pdf")
    
    with open(file_path, "wb") as f:
        f.write(file_bytes)
        
    # Use st.status to show the user exactly what is happening
    with st.status("Initializing AI Engine...", expanded=True) as status:
        st.write("📄 Extracting text and tables from PDF...")
        st.write("🧠 Generating embeddings (This takes 1-2 mins for large PDFs)...")
        st.write("🗄️ Building FAISS Vector Database...")
        
        # Load pipeline
        vectorstore = process_pdf(file_hash, file_path)
        llm = get_llm()
        web_search = get_web_search()
        
        status.update(label="✅ Document Processed! You can now ask questions.", state="complete", expanded=False)
    
    # Chat Memory
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask a question about the report..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing..."):
                response = ask_agent(prompt, vectorstore, llm, web_search)
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})

else:
    st.info("Please upload a financial earnings PDF to begin.")