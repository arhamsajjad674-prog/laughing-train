# Example using OpenAI (requires API key)
from openai import OpenAI
client = OpenAI()

response = client.audio.speech.create(
    model="tts-1-hd",
    voice="alloy",
    input="Welcome to our custom text-to-speech system."
)
response.stream_to_file("output.mp3")