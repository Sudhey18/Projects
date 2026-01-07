from crawlers.website_crawler import crawl_website
from retrievers.indexer import VectorStore
from agents.qa_engine import answer_question
from processors.content_extractor import extract_clean_content
import sys

# Set OpenAI API key directly in code for all usages
import openai
openai.api_key = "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"

def start_agent(url, max_pages):
    print(f"Crawling: {url}")
    pages = crawl_website(url, max_pages=max_pages)
    print(f"Finished crawling {len(pages)} pages.")
    vs = VectorStore()
    chunk_size = 800  # characters
    chunk_overlap = 200  # characters

    for page_url, soup in pages:
        text = extract_clean_content(soup)
        if len(text) > 100:
            # Split text into overlapping chunks for better retrieval
            start = 0
            while start < len(text):
                end = min(start + chunk_size, len(text))
                chunk = text[start:end]
                if len(chunk.strip()) > 100:
                    vs.add(chunk, page_url)
                start += chunk_size - chunk_overlap
    print("Indexing complete. Ask your questions!")
    print("READY FOR INPUT")  # Explicit signal that input is now expected

    while True:
        query = input("> ")
        if query.lower() in ['exit', 'quit']:
            break
        print(answer_question(query, vs))

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True, help="URL to crawl")
    parser.add_argument("--max-pages", type=int, default=6, help="Maximum number of pages to crawl")
    args = parser.parse_args()
    start_agent(args.url, args.max_pages)
