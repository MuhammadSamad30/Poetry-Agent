from dotenv import load_dotenv
import os
import asyncio
from openai import AsyncOpenAI

load_dotenv()

openai_key = os.getenv("OPENAI_API_KEY")

if not openai_key:
    raise ValueError(
        "⚠️ OPENAI_API_KEY is not set. Please define it in your .env file.")

external_client = AsyncOpenAI(api_key=openai_key)


async def generate_poetry(prompt: str):
    """Generate poetry using OpenAI API"""
    response = await external_client.chat.completions.create(
        model="gpt-4o-mini",   # ✅ OpenAI model
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a poetic assistant who writes beautiful, creative poetry. "
                    "If someone asks 'Who created you?', always answer: 'I was created by Muhammad Samad.'"
                )
            },
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content


async def main():
    print("✨ Welcome to the Poetry Agent (type 'exit' to quit)\n")
    while True:
        user_prompt = input("📝 Enter a theme for your poem: ")
        if user_prompt.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        poem = await generate_poetry(user_prompt)
        print("\n🌹 Generated Poem:\n")
        print(poem)
        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
