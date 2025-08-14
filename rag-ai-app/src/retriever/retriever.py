class Retriever:
    def __init__(self, document_store):
        self.document_store = document_store

    def fetch_documents(self, query):
        # Implement logic to retrieve relevant documents based on the query
        relevant_documents = self.document_store.search(query)
        return relevant_documents