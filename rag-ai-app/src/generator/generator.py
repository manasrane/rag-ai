from transformers import pipeline

class HFModel:
    def __init__(self, model_name="gpt2"):
        self.generator = pipeline("text-generation", model=model_name, device=-1)
    def generate(self, context):
        result = self.generator(
            context,
            max_new_tokens=50,           # Use max_new_tokens instead of max_length
            truncation=True,             # Explicitly enable truncation
            pad_token_id=50256           # Set pad_token_id to eos_token_id for GPT2
        )
        return result[0]['generated_text']

class Generator:
    def __init__(self, model=None):
        self.model = model if model else HFModel()

    def generate_response(self, context):
        response = self.model.generate(context)
        return response