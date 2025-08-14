def preprocess_text(text):
    # Function to preprocess input text
    return text.strip().lower()

def format_response(response):
    # Function to format the generated response
    return f"Response: {response}"

def extract_keywords(query):
    # Function to extract keywords from the query
    return query.split()