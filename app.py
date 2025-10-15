from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from PIL import Image
import pdf2image
import google.generativeai as genai
import io
import base64

# Configure google api key
genai.configure(api_key = os.getenv("GOOGLE_API_KEY"))

def get_gemini_response(input, pdf_content, prompt):
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content([input, pdf_content[0], prompt])
    return response.text

def input_pdf_setup(uploaded_file):
    if uploaded_file is not None:
    ## convert the pdf to image
        images = pdf2image.convert_from_bytes(uploaded_file.read(), poppler_path=r"C:\poppler-24.08.0\Library\bin")

        first_page = images[0]
        ## convert to bytes
        img_byte_arr = io.BytesIO()
        first_page.save(img_byte_arr, format = "JPEG")
        img_byte_arr = img_byte_arr.getvalue()

        pdf_parts = [
            {
                "mime_type" : "image/jpeg",
                "data": base64.b64encode(img_byte_arr).decode()  #encode to base64
            }
        ]
        return pdf_parts
    else:
        raise FileNotFoundError("No File Uploaded")
    
## Streamlit App
st.set_page_config(page_title= "ATS Resume Expert")
st.header("ATS Tracking System")
input_text = st.text_area("Job Description: ", key="input")
uploaded_file = st.file_uploader("Uploaded your Resume(PDF)", type=["pdf"])

if uploaded_file is not None:
    st.write("PDF uploaded successfully")

submit1 = st.button("Tell me About the Resume")

submit2 = st.button("How can I improvise my skills")

submit3 = st.button("What are the Keywords that are missing")

submit4 = st.button("Percentage Match")

input_prompt1= """
 You are an experienced Technical Human Resource Manager with tech experience in the field of Data Science, Big Data Engineering, Data Analyst, 
 your task is to review the provided resume against the job description for this profiles. 
 Please share your professional evaluation on whether the candidate's profile aligns with the role. 
 Highlight the strengths and weaknesses of the applicant in relation to the specified job requirements.
"""

input_prompt2 = """
You are an expert Technical HR Manager with experience in Data Science, Big Data Engineering, and Data Analytics hiring. 
Given the candidate's resume and the job description, provide a concise, structured evaluation covering:
1. Alignment with the role requirements.
2. Key strengths relevant to the position.
3. Gaps or weaknesses to improve for better fit.
4. Practical suggestions to enhance the candidate’s skills and employability.
"""
input_prompt3 = """
You are an experienced Technical HR Manager specializing in Data Science, Big Data Engineering, and Data Analytics hiring. 
Compare the candidate's resume with the provided job description and identify important keywords, technical skills, and domain-specific terms that are present in the job description but missing from the resume. 
List these missing keywords clearly and concisely.
"""


input_prompt4 = """
You are an expert ATS (Applicant tracking System) scanner with deep understanding in Data Science, Big Data Engineering, and Data Analytics hiring. 
Your task is to evaluate the candidate's resume with the provided job description and return: 
1. A percentage match score (0–100%) indicating how well the resume aligns with the role. 
2. A short explanation (2–3 bullet points) justifying the score, highlighting the main strengths and gaps.
"""

if submit1:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_prompt1, pdf_content, input_text)
        st.subheader("The Response is")
        st.write(response)
    else:
        st.write("please upload the resume")

elif submit2:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_prompt2, pdf_content, input_text)
        st.subheader("The Response is")
        st.write(response)
    else:
        st.write("please upload the resume")

elif submit3:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_prompt3, pdf_content, input_text)
        st.subheader("The Response is")
        st.write(response)
    else:
        st.write("please upload the resume")

elif submit4:
    if uploaded_file is not None:
        pdf_content = input_pdf_setup(uploaded_file)
        response = get_gemini_response(input_prompt4, pdf_content, input_text)
        st.subheader("The Response is")
        st.write(response)
    else:
        st.write("please upload the resume")