import os
import io
import json
import pypdf
from fastapi import FastAPI, UploadFile, File, HTTPException
from google import genai
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
app = FastAPI()

@app.post("/parse-resume")
def parse_resume(file: UploadFile = File(...)):
    # 1. Validate file extension
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")
            
    # 2. Read file bytes and validate size (2MB limit)
    file_bytes = file.file.read()
    if len(file_bytes) > 2 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="File too large. Maximum size is 2MB.")
            
    # 3. Extract text from PDF
    try:
        pdf_file = io.BytesIO(file_bytes)
        reader = pypdf.PdfReader(pdf_file)
        text_content = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_content.append(page_text)
        resume_text = "\n".join(text_content).strip()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to parse PDF file: {str(e)}")
            
    if not resume_text:
        raise HTTPException(status_code=400, detail="Could not read any text from the PDF. Is it empty or scanned?")
            
    # 4. Construct prompt
    prompt = f"""
    You are a resume parsing assistant. Extract the following information from the resume below and return it as a valid JSON object with these exact keys:
    name
    email
    phone
    skills (as a list)
    work_experience (as a list of objects with company, role, and duration)
    education (as a list of objects with institution, degree, and year)
    Return only the JSON object. No explanation, no extra text.
    Resume: {resume_text}
    """
        
    # 5. Call Gemini
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=prompt
    )
    raw_text = response.text
        
    # 6. Clean and parse JSON response
    cleaned = raw_text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    parsed = json.loads(cleaned)
        
    return parsed
