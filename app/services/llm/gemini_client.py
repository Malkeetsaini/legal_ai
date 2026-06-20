# import google.generativeai as genai
from google import genai

from app.core.config import settings


# genai.configure(
#     api_key=settings.GEMINI_API_KEY
# )

client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)

# model = genai.GenerativeModel(
#     "gemini-2.5-flash"
# )


class GeminiClient:

    @staticmethod
    def generate(prompt: str):

        # response = model.generate_content(
        #     prompt
        # )

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            # config=types.GenerateContentConfig(
            #     tools=tools
            # )
        )

        return response.text