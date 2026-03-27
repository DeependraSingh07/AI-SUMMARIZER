from fastapi import FastAPI, UploadFile, File
from app.summarizer import summarize_text
from app.pdf_reader import extract_text_from_pdf
from app.youtube_utils import get_transcript_from_youtube

app = FastAPI()

@app.get("/")
def root():
    return {"message": "AI Summarizer API running"}

@app.post("/summarize/text")
def summarize(payload: dict):
    return {"summary": summarize_text(payload["text"])}

@app.post("/summarize/pdf")
async def summarize_pdf(file: UploadFile = File(...)):
    text = extract_text_from_pdf(file.file)
    return {"summary": summarize_text(text)}

@app.post("/summarize/youtube")
def summarize_youtube(payload: dict):
    try:
        transcript = get_transcript_from_youtube(payload["url"])
        summary = summarize_text(transcript)
        return {"summary": summary}

    except Exception as e:
        return {
            "error": str(e)
        }

