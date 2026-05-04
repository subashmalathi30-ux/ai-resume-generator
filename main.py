from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq

app = FastAPI()

# Your Groq API key
GROQ_API_KEY = "YOUR_GROQ_API_KEY_HERE"

# Initialize Groq
groq_client = Groq(api_key=GROQ_API_KEY)

# Request model for resume
class ResumeRequest(BaseModel):
    name: str
    skills: str
    experience: str
    education: str
    job_description: str

# Request model for cover letter
class CoverLetterRequest(BaseModel):
    name: str
    skills: str
    experience: str
    job_description: str

@app.get("/")
def read_root():
    return {"message": "AI Resume & Cover Letter Generator"}

# Resume Generator endpoint
@app.post("/generate-resume")
async def generate_resume(request: ResumeRequest):
    try:
        prompt = f"""
        Create a professional resume for:
        
        Name: {request.name}
        Skills: {request.skills}
        Experience: {request.experience}
        Education: {request.education}
        Target Job: {request.job_description}
        
        Write a complete resume with:
        - Professional Summary
        - Skills section
        - Work Experience
        - Education
        """
        
        completion = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert resume writer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        generated_resume = completion.choices[0].message.content
        
        return {
            "generated_resume": generated_resume,
            "suggestions": "Add numbers and achievements to your experience"
        }
        
    except Exception as e:
        return {"error": str(e)}

# Cover Letter Generator endpoint
@app.post("/generate-cover-letter")
async def generate_cover_letter(request: CoverLetterRequest):
    try:
        prompt = f"""
        Write a professional cover letter for:
        
        Name: {request.name}
        Skills: {request.skills}
        Experience: {request.experience}
        Job Description: {request.job_description}
        
        Make it:
        - Professional and enthusiastic
        - Highlight relevant skills
        - Keep to 3-4 paragraphs
        """
        
        completion = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are an expert cover letter writer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        
        generated_letter = completion.choices[0].message.content
        
        return {"cover_letter": generated_letter}
        
    except Exception as e:
        return {"error": str(e)}