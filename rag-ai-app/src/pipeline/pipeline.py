class Pipeline:
    def __init__(self, retriever, generator):
        self.retriever = retriever
        self.generator = generator

    def run(self, query):
        documents = self.retriever.fetch_documents(query)
        response = self.generator.generate_response(documents)
        return response