from google import genai
from openai import OpenAI
from quizroom.config import settings

class GeminiClass:
    def __init__(self):
        self.client = OpenAI(api_key='f{settings.OPENAI_API_KEY}')

    def generate_quiz_title(self, description):
        prompt = """


            """