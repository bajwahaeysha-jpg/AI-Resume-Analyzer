
# ResumeAI - AI Resume Analyzer

An AI-powered resume analysis application built with Python,
Streamlit and Google Gemini API.

ResumeAI helps job seekers compare their resumes with job
descriptions, identify skill gaps and receive personalized
career recommendations.

## Features

- PDF resume upload and text extraction
- Automatic technical skill detection
- Resume and job description comparison
- Skill match percentage
- Matching and missing skill identification
- AI-powered career recommendations
- Interactive dashboard
- Custom CSS styling
- Secure API key management

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyPDF
- Python-dotenv
- HTML
- CSS
- Regular Expressions

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the required dependencies:

   pip install -r requirements.txt

4. Create a .env file in the project directory.

5. Add your Gemini API key:

   GEMINI_API_KEY=your_api_key_here

6. Run the application:

   python -m streamlit run app.py

## How It Works

1. Upload your resume in PDF format.
2. Paste a job description.
3. Click Analyze My Resume.
4. View your skill match percentage and missing skills.
5. Receive AI-powered career recommendations.

## Limitations

The skill match percentage is based on a predefined
technical skills list. It is not an official ATS score
or a prediction of hiring success.

AI recommendations depend on Gemini API availability.

## Future Improvements

- Expanded technical skills database
- Support for additional resume formats
- Downloadable analysis reports
- Advanced AI-based resume analysis
- Cloud deployment

## Author

Ayesha Mustansar

Built as part of my learning journey in Python,
Artificial Intelligence and software development.
