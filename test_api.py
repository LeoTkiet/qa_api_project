import requests

# local direction
URL = "http://127.0.0.1:8000/predict"

# Test case 1: Normal question
payload_1 = {
    "question": "Thủ đô của Việt Nam là gì?",
    "context": "Việt Nam là một quốc gia nằm ở khu vực Đông Nam Á. Thủ đô của Việt Nam là Hà Nội, một thành phố ngàn năm văn hiến."
}

# Test case 2: English question (because this model is trained on English, it will be better)
payload_2 = {
    "question": "Who is the founder of Microsoft?",
    "context": "Microsoft was founded by Bill Gates and Paul Allen on April 4, 1975, to develop and sell BASIC interpreters for the Altair 8800."
}

def test_qa_api(payload):
    print(f"\nSending question: '{payload['question']}'")
    try:
        response = requests.post(URL, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            print("=> ANSWER:", result['answer'])
            print("=> SCORE:", round(result['score'], 4))
        else:
            print(f"Error {response.status_code}: {response.text}")
            
    except Exception as e:
        print("Error connecting to API:", e)

if __name__ == "__main__":
    print("--- START TESTING API ---")
    test_qa_api(payload_1)
    test_qa_api(payload_2)
    print("--- FINISHED ---")