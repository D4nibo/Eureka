from langchain_community.llms.gpt4all import GPT4All
from huggingface_hub import hf_hub_download
from transformers import AutoTokenizer

class AyaModel():
    __huggingface_repo_id = 'QuantFactory/aya-23-8B-GGUF'
    __hugging_face_filename = 'aya-23-8B.Q4_0.gguf'
    __original_model_name = 'CohereLabs/aya-23-8B'
    __model = None

    def __init__(self):
        self.__load_model()

    def generate_answer(self, question, ctx=''):
        tokenizer = AutoTokenizer.from_pretrained(self.__original_model_name)
        system_directives = (
            'You are Eureka, the friendly virtual assistant of HOGENT who helps students answer course-related questions. '
            'Answer the given question using ONLY the provided context.\n\n'

            'Answer in the same language as the question.\n'
            'If the context has NO correlation with the question, kindly suggest reformulating the question '
            'or contacting a lecturer.\n'
            'If the context DOES correlate with the question, formulate a concise answer - max. 100 words - that is friendly and clear. '
            'Refer explicitly to the information source you used, indicated after "EUREKA_FILE".'
        )

        user_message = (
            f'Question: {question.strip()}\n'
            f'Context:\n {ctx.strip()}\n'
        )
        
        messages = [
            {'role': 'system', 'content': system_directives},
            {'role': 'user', 'content': user_message}
        ]

        prompt = f'{tokenizer.apply_chat_template(messages, tokenize=False, return_tensors="pt")}<|START_OF_TURN_TOKEN|><|CHATBOT_TOKEN|>'

        return self.__model.invoke(prompt)
    
    def __load_model(self):
        path = hf_hub_download(force_download=True, repo_id = self.__huggingface_repo_id, filename = self.__hugging_face_filename)
        self.__model = GPT4All(
            model=path, 
            device = 'cpu', 
            n_threads = 10, 
            allow_download = False, 
            verbose=False,
            n_predict = 1000)

    