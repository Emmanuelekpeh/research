import streamlit as st
from llama_cpp import Llama
from job_search import download_model, search_web_for_jobs, analyze_jobs_with_model

# Configure the page
st.set_page_config(page_title="AI Job Searcher", page_icon="💼", layout="wide")

# Cache the model so it only loads once when the app starts, 
# rather than reloading every time you click a button.
@st.cache_resource(show_spinner="Loading AI Model into memory...")
def get_model():
    model_path = download_model()
    return Llama(model_path=model_path, n_ctx=2048, verbose=False)

st.title("💼 AI Job Search Dashboard")
st.markdown("Search the web for jobs and let the local 0.5B AI analyze the best opportunities.")

# Load model (cached)
llm = get_model()

# Sidebar settings
with st.sidebar:
    st.header("⚙️ Settings")
    max_results = st.slider("Max Search Results", min_value=3, max_value=20, value=10)
    st.markdown("---")
    st.info("Powered by DuckDuckGo Search & Qwen 2.5 (0.5B) running locally on CPU.")

# Main interface
query = st.text_input("Enter your job search query:", placeholder="e.g., remote python developer jobs greenhouse")

if st.button("Search & Analyze", type="primary"):
    if not query:
        st.warning("Please enter a search query.")
    else:
        # Step 1: Search the web
        with st.spinner(f"Searching web for '{query}'..."):
            results = search_web_for_jobs(query, max_results=max_results)
        
        if not results:
            st.error("No results found. Try a different query.")
        else:
            st.success(f"Found {len(results)} search results!")
            
            # Show raw results in an expandable section
            with st.expander("View Raw Search Results"):
                for i, res in enumerate(results):
                    st.markdown(f"**{i+1}. [{res.get('title')}]({res.get('href')})**")
                    st.write(res.get('body'))
                    st.markdown("---")
            
            # Step 2: Analyze with AI
            with st.spinner("🤖 AI is analyzing the results..."):
                analysis = analyze_jobs_with_model(llm, query, results)
            
            # Display final analysis
            st.subheader("🤖 AI Job Analysis")
            st.markdown(analysis)
