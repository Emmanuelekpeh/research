# Replit 0.5B Job Searcher

A lightweight job searcher designed to run on Replit. It uses `duckduckgo-search` to find jobs on the web and a 0.5B parameter LLM (Qwen 2.5) to parse and format the results.

## Setup on Replit

1. Create a new Python Repl.
2. Clone your GitHub repository or upload the files.
3. Open the Shell in Replit and install the requirements:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the Streamlit dashboard:
   ```bash
   streamlit run app.py
   ```
   *(Alternatively, run the CLI version with `python job_search.py`)*

## How it works

1. **Search**: Uses DuckDuckGo to search the web for your query (e.g., "remote python developer jobs greenhouse").
2. **Model**: Automatically downloads a quantized version of `Qwen2.5-0.5B-Instruct` (~400MB) which easily fits in Replit's free tier RAM.
3. **Analyze**: The LLM reads the search results and extracts the best job opportunities, formatting them nicely with links.

*Note: The first run will take a minute to download the model.*
