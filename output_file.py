import requests

# Initialize models
response = requests.post("http://localhost:5000/initialize")
print(response.json())

# Upload PDF
with open("sample.pdf", "rb") as file:
    files = {"file": file}
    response = requests.post("http://localhost:5000/upload_pdf", files=files)
    print(response.json())

# Query documents
data = {"question": "What are the key areas of AI ?"}
response = requests.post("http://localhost:5000/query", json=data)
print(response.json())