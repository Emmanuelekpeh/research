from job_search import download_model, search_web_for_jobs, analyze_jobs_with_model
from llama_cpp import Llama

def test():
    print("Testing local job searcher...")
    model_path = download_model()
    print(f"Model path: {model_path}")
    
    llm = Llama(model_path=model_path, n_ctx=2048, verbose=False)
    
    query = "remote python developer jobs"
    print(f"Searching for: {query}")
    results = search_web_for_jobs(query, max_results=3)
    
    print(f"Found {len(results)} results. Analyzing...")
    analysis = analyze_jobs_with_model(llm, query, results)
    
    print("\n--- ANALYSIS ---")
    print(analysis)
    print("----------------")

if __name__ == "__main__":
    test()
