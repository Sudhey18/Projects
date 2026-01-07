import openai

# Set OpenAI API key directly in code
openai.api_key = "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"

def answer_question(query, vector_store):
    matches = vector_store.search(query)
    if not matches:
        return "Sorry, I couldn't find relevant information in the docs."

    context = "\n---\n".join([match[0] for match in matches])
    sources = "\n".join([f"- {match[1]}" for match in matches])

    prompt = f"""Answer the question based on the following help docs:\n\n{context}\n\nQ: {query}\nA:"""
    response = openai.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )
    answer = response.choices[0].message.content
    return f"{answer}\n\nSources:\n{sources}"
