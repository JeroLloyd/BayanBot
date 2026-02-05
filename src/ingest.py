import os
import shutil
from dotenv import load_dotenv
from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_community.vectorstores import FAISS # <--- CHANGED to FAISS

# Load API keys
load_dotenv()

# CONFIGURATION
DATA_PATH = "data/raw_policies"
DB_PATH = "data/vector_db"
HF_MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

def ingest_knowledge_base():
    print(f"🚀 STARTING INGESTION with {HF_MODEL_NAME}...")

    # 1. LOAD DOCUMENTS
    headers_to_split_on = [
        ("#", "Topic"),
        ("##", "Section"),
        ("###", "Subsection"),
    ]
    
    markdown_splitter = MarkdownHeaderTextSplitter(headers_to_split_on=headers_to_split_on)
    
    all_chunks = []
    
    # Check if data exists
    if not os.path.exists(DATA_PATH):
        print(f"⚠️ Error: {DATA_PATH} not found. Did you run the generator?")
        return

    for filename in os.listdir(DATA_PATH):
        if filename.endswith(".md"):
            file_path = os.path.join(DATA_PATH, filename)
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            md_header_splits = markdown_splitter.split_text(content)
            
            for split in md_header_splits:
                split.metadata["source"] = filename
                
            all_chunks.extend(md_header_splits)
            print(f"   [Parsed] {filename} -> {len(md_header_splits)} semantic chunks.")

    # 2. EMBED & STORE
    print("   [Loading Model] Downloading/Loading HuggingFace model...")
    embedding_model = HuggingFaceEmbeddings(model_name=HF_MODEL_NAME)
    
    print(f"   [Embedding] Vectorizing {len(all_chunks)} chunks locally...")
    
    # Create the vector database using FAISS
    vector_db = FAISS.from_documents(
        documents=all_chunks,
        embedding=embedding_model
    )
    
    # Save locally
    vector_db.save_local(DB_PATH)
    
    print(f"✅ SUCCESS! Knowledge base saved to {DB_PATH}")

def test_retrieval():
    print("\n🔎 RUNNING DIAGNOSTIC TEST...")
    
    embedding_model = HuggingFaceEmbeddings(model_name=HF_MODEL_NAME)
    
    # Load FAISS DB
    try:
        vector_db = FAISS.load_local(DB_PATH, embedding_model, allow_dangerous_deserialization=True)
        
        query = "magkano ang clearance?"  
        print(f"   [Querying] '{query}'")
        
        results = vector_db.similarity_search(query, k=2)
        
        if results:
            print(f"   [Retrieved Top Result] {results[0].page_content[:150]}...")
            print("   [Status] System Operational.")
        else:
            print("   [Error] No results found.")
    except Exception as e:
        print(f"   [Error] Could not load database: {e}")

if __name__ == "__main__":
    ingest_knowledge_base()
    test_retrieval()