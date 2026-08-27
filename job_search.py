import os
import json
from duckduckgo_search import DDGS
from huggingface_hub import hf_hub_download
from llama_cpp import Llama

# Model settings
# Using Qwen2.5-0.5B-Instruct GGUF (Q4_K_M) which is ~400MB and runs extremely fast on Replit CPU
REPO_ID = "Qwen/Qwen2.5-0.5B-Instruct-GGUF"
FILENAME = "qwen2.5-0.5b-instruct-q4_k_m.gguf"
MODEL_PATH = os.path.join(os.getcwd(), FILENAME)

def download_model():
    if not os.path.exists(MODEL_PATH):
        print(f"Downloading {FILENAME} (this might take a minute)...")
        hf_hub_download(
            repo_id=REPO_ID, 
            filename=FILENAME, 
            local_dir=os.getcwd()
        )
        print("Download complete!")
    return MODEL_PATH

def search_web_for_jobs(query, max_results=10):
    print(f"\nSearching web for: '{query}'...")
    results = []
    try:
        with DDGS() as ddgs:
            for r in ddgs.text(query, max_results=max_results):
                results.append(r)
    except Exception as e:
        print(f"Search error: {e}")
    return results

def analyze_jobs_with_model(llm, query, search_results):
    print("\nAnalyzing search results with 1B model...")
    
    # Prepare the context
    context = "Here are some search results for job listings:\n\n"
    for i, res in enumerate(search_results):
        context += f"Result {i+1}:\nTitle: {res.get('title')}\nLink: {res.get('href')}\nSnippet: {res.get('body')}\n\n"
        
    prompt = f"""<|im_start|>system
You are a helpful AI job search assistant. Your task is to review web search results for job listings and extract the most relevant jobs based on the user's query.
Format the output as a clean, readable list of jobs with their titles, links, and a brief summary of why it matches.<|im_end|>
<|im_start|>user
User Query: {query}

{context}
Please extract the best job opportunities from these results.<|im_end|>
<|im_start|>assistant
"""

    # Generate response
    output = llm(
        prompt,
        max_tokens=512,
        stop=["<|im_end|>"],
        echo=False,
        temperature=0.3,
        top_p=0.9
    )
    
    return output['choices'][0]['text'].strip()

def main():
    print("=== Replit 1B Job Searcher ===")
    
    # 1. Download/Load Model
    model_path = download_model()
    print("Loading model into memory...")
    # n_ctx=2048 is usually enough for search results + response
    llm = Llama(model_path=model_path, n_ctx=2048, verbose=False)
    
    while True:
        # 2. Get Query
        query = input("\nEnter job search query (or 'quit' to exit): ")
        if query.lower() in ['quit', 'exit', 'q']:
            break
            
        if not query.strip():
            continue
            
        # 3. Search
        results = search_web_for_jobs(query)
        if not results:
            print("No results found. Try a different query.")
            continue
            
        # 4. Analyze
        analysis = analyze_jobs_with_model(llm, query, results)
        
        # 5. Output
        print("\n" + "="*40)
        print("🤖 AI JOB ANALYSIS")
        print("="*40)
        print(analysis)
        print("="*40)

if __name__ == "__main__":
    main()
