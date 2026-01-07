from crawlers.website_crawler import crawl_website
from processors.content_extractor import extract_clean_content
from retrievers.indexer import VectorStore
from agents.qa_engine import answer_question

def start_agent(url):
    print(f"Crawling: {url}")
    pages = crawl_website(url)
    print(f"Extracted {len(pages)} pages.")

    vs = VectorStore()
    for page_url, soup in pages:
        text = extract_clean_content(soup)
        if len(text) > 100:
            vs.add(text, page_url)

    print("Indexing complete. Ask your questions!")
    while True:
        query = input("> ")
        if query.lower() in ["exit", "quit"]:
            break
        print(answer_question(query, vs))
