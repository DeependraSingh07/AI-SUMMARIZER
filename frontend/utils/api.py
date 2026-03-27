import requests

BASE_URL = "http://127.0.0.1:8000"

def summarize_pdf(file):
    return requests.post(
        f"{BASE_URL}/summarize/pdf",
        files={"file": file}
    ).json()

def summarize_youtube(url):
    return requests.post(
        f"{BASE_URL}/summarize/youtube",
        json={"url": url}
    ).json()
