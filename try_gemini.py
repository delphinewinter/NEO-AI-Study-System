from dotenv import load_dotenv
from google import genai
load_dotenv()
client = genai.Client()

interaction = client.interactions.create(
    model="gemini-helium",
    input="What is an AI Study System"
)
print(interaction.output_text)
