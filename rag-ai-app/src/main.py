# filepath: /rag-ai-app/rag-ai-app/src/main.py

from retriever.retriever import Retriever
from generator.generator import Generator
from pipeline.pipeline import Pipeline

class SimpleDocumentStore:
    def __init__(self):
        self.documents = [
            "Retrieval-Augmented Generation combines retrieval and generation.",
            "RAG models use external knowledge sources.",
            "Benefits include improved factual accuracy."
        ]
    def search(self, query):
        # Return all documents for demo purposes
        return self.documents
    
def main():
    # Initialize the retriever and generator
    document_store = SimpleDocumentStore()
    retriever = Retriever(document_store)
    generator = Generator()
    
    # Create the pipeline
    rag_pipeline = Pipeline(retriever, generator)
    
    # Example query
    query = "What are the benefits of Retrieval-Augmented Generation?"
    
    # Run the RAG process
    response = rag_pipeline.run(query)
    
    # Print the generated response
    print("Generated Response:", response)

if __name__ == "__main__":
    main()