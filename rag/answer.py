def generate_answer(query, docs):
    if not docs:
        return "I don't have enough information to answer that safely."

    context = " ".join([d.page_content for d in docs])

    return f"""
Based on available yoga knowledge:

{context}

(This response is generated from retrieved knowledge only.)
"""
