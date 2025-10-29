from dotenv import load_dotenv
import os
from openai import OpenAI

def test_setup():
    print("1. Loading environment variables...")
    load_dotenv()
    
    print("\n2. Checking OpenAI API key...")
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        print("✓ API key found")
        print(f"✓ API key starts with: {api_key[:7]}...")
    else:
        print("✗ No API key found in .env file")
    
    print("\n3. Testing OpenAI API connection...")
    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Say 'Hello, I am working!' if you can read this."}],
            max_tokens=20
        )
        print("✓ Successfully connected to OpenAI API")
        print(f"✓ Response received: {response.choices[0].message.content}")
    except Exception as e:
        print(f"✗ Error connecting to OpenAI API: {str(e)}")

if __name__ == "__main__":
    test_setup()