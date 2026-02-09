from transformers import AutoTokenizer, AutoModelForCausalLM
from core.config import settings

class ModelManager:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self.tokenizer = None
        self.model = None
        self._initialized = True
    
    def _load_model(self):
        """Lazy load model on first use"""
        if self.model is None:
            print(f"Loading model: {settings.MODEL_NAME}...")
            self.tokenizer = AutoTokenizer.from_pretrained(settings.MODEL_NAME)
            self.model = AutoModelForCausalLM.from_pretrained(settings.MODEL_NAME)
            print("Model loaded successfully!")
    
    def generate_response(self, messages: list, max_tokens: int) -> str:
        self._load_model()
        
        inputs = self.tokenizer.apply_chat_template(
            messages,
            add_generation_prompt=True,
            tokenize=True,
            return_dict=True,
            return_tensors="pt",
        ).to(self.model.device)
        
        outputs = self.model.generate(**inputs, max_new_tokens=max_tokens)
        response = self.tokenizer.decode(
            outputs[0][inputs["input_ids"].shape[-1]:], 
            skip_special_tokens=True
        )
        return response

model_manager = ModelManager()
