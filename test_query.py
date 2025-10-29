import requests

def test_api():
    url = "http://127.0.0.1:8000/query"
    data = {
        "question": "What is artificial intelligence?",
        "top_k": 5
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("\nResponse:")
            print(response.json())
        else:
            print("\nError:")
            print(response.text)
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    test_api()