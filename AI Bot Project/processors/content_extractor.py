def extract_clean_content(soup):
    # Remove nav, footer, header, scripts
    for tag in soup(["nav", "footer", "header", "script", "style"]):
        tag.decompose()
    text = soup.get_text(separator="\n")
    return text.strip()
