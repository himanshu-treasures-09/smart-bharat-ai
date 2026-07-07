import streamlit as st
from google import genai
from fpdf import FPDF

# --------------------
# CONFIG
# --------------------
st.set_page_config(
    page_title="Smart Bharat AI",
    page_icon="🏛️",
    layout="wide"
)
st.markdown("""
<style>

.main-title{
    font-size:48px;
    font-weight:bold;
    text-align:center;
    color:#FF9933;
}

.sub-title{
    text-align:center;
    font-size:22px;
    color:white;
}

.hero{
    background:linear-gradient(90deg,#FF9933,#138808);
    padding:30px;
    border-radius:15px;
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1 class="main-title">🏛 Smart Bharat AI</h1>
<p class="sub-title">
Empowering Citizens with AI-Powered Governance
</p>
</div>
""", unsafe_allow_html=True)

# --------------------
# DASHBOARD
# --------------------
st.markdown("## 📊 Smart Bharat Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("🏛 Government Schemes", "500+")

with col2:
    st.metric("🌍 Languages", "5")

with col3:
    st.metric("🤖 AI Assistant", "24/7")

import os

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

# --------------------
# UI
# --------------------
st.title("🏛️ Smart Bharat AI")
st.subheader("Empowering Citizens with Smart Governance & Instant Assistance")

st.sidebar.title("🇮🇳 Smart Bharat AI")

st.sidebar.success("AI Powered Civic Companion")

language = st.sidebar.selectbox(
    "🌍 Choose Language",
    [
        "English",
        "Hindi (हिन्दी)",
        "Tamil (தமிழ்)",
        "Telugu (తెలుగు)",
        "Bengali (বাংলা)"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown("### 💡 Example Queries")

st.sidebar.info("""
🌾 I am a farmer from Bihar

🎓 Scholarship for students

👵 Widow Pension Scheme

🆔 How to apply for Aadhaar?

🍚 How to apply for a Ration Card?

🏥 Ayushman Bharat Eligibility
""")

st.sidebar.markdown(
    "<h2 style='text-align:center;'>🚀 Choose Service</h2>",
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "",
    [
        "🏛 Government Scheme Finder",
        "📢 Complaint Generator",
        "🤖 Ask Smart Bharat AI"
    ]
)

def ask_gemini(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return str(e)

# ==========================================================
# TAB 1 : SCHEME FINDER
# ==========================================================
if page == "🏛 Government Scheme Finder":

    st.header("🏛 Government Scheme Finder")

    query = st.text_area(
        "Enter your profile or question"
    )

    if st.button("🔍 Analyze"):

        if query:

            prompt = f"""
You are Smart Bharat AI, an expert assistant for Indian Government schemes.

IMPORTANT RULES:
- Respond ONLY in {language}.
- Do NOT use English unless the selected language is English.
- Translate ALL headings, bullet points, and explanations into {language}.
- If the selected language is Hindi, write completely in Hindi.
- If the selected language is Tamil, write completely in Tamil.
- If the selected language is Telugu, write completely in Telugu.
- If the selected language is Bengali, write completely in Bengali.

User Query:
{query}

Suggest the TOP 3 most relevant Indian Government schemes.

Return the answer in beautiful Markdown format.

For every scheme use this structure:

# 🌾 Scheme Name

## 📌 Eligibility
- ...

## 🎁 Benefits
- ...

## 📄 Required Documents
- ...

## 📝 How to Apply
- ...

## 🔗 Official Website
- Mention the official government website if available.

At the end add:

## 💡 AI Recommendation

Explain in 2–3 lines which scheme is best for the user and why.

Keep the response simple, attractive, well formatted, and easy to understand.
"""

            with st.spinner("Analyzing..."):
                result = ask_gemini(prompt)

            st.success("✅ Personalized Government Schemes Found")

            with st.container(border=True):
                st.markdown("## 🎯 AI Recommendation")
                st.markdown(result)

            # PDF Download
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Helvetica", size=12)

            clean_result = result.encode(
                "latin-1", "replace"
            ).decode("latin-1")

            pdf.multi_cell(0, 10, clean_result)

            pdf.output("scheme_report.pdf")

            with open("scheme_report.pdf", "rb") as file:
                st.download_button(
                    "📄 Download Scheme Report",
                    data=file,
                    file_name="scheme_report.pdf",
                    mime="application/pdf"
                )

            st.markdown("---")
            st.subheader("🔗 Official Government Portals")

            c1, c2, c3, c4 = st.columns(4)

            with c1:
                st.link_button(
                    "🌾 PM-KISAN",
                    "https://pmkisan.gov.in/"
                )

            with c2:
                st.link_button(
                    "🏛 myScheme",
                    "https://www.myscheme.gov.in/"
                )

            with c3:
                st.link_button(
                    "🪪 UIDAI",
                    "https://uidai.gov.in/"
                )

            with c4:
                st.link_button(
                    "📂 DigiLocker",
                    "https://www.digilocker.gov.in/"
                )

        else:
            st.warning("Please enter your profile first.")

# ==========================================================
# TAB 2 : COMPLAINT GENERATOR
# ==========================================================
if page == "📢 Complaint Generator":

    st.header("📢 Complaint Generator")

    category = st.selectbox(
        "Category",
        [
            "Road",
            "Water",
            "Electricity",
            "Garbage",
            "Other"
        ]
    )

    issue = st.text_area(
        "Describe the issue"
    )

    if st.button("📨 Generate Complaint"):

        if issue:

            prompt = f"""
You are Smart Bharat AI.

The user selected language: {language}

IMPORTANT INSTRUCTION:
- Write the ENTIRE complaint ONLY in {language}.
- Do NOT use English unless the selected language is English.

Category:
{category}

Issue:
{issue}

Write a professional complaint letter including:
- Subject
- Respected Sir/Madam
- Description
- Request for action
- Closing
- Placeholders:
  [Name]
  [Address]
  [Phone]
  [Date]
"""

            with st.spinner("Generating Complaint..."):
                result = ask_gemini(prompt)

            st.success("✅ Complaint Generated Successfully")

            with st.container(border=True):
                st.markdown("## 📄 Official Complaint")
                st.text_area(
                    "Copy & Submit",
                    value=result,
                    height=350
                )

            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Helvetica", size=12)

            clean_result = result.encode(
                "latin-1", "replace"
            ).decode("latin-1")

            pdf.multi_cell(0, 10, clean_result)

            pdf.output("complaint.pdf")

            with open("complaint.pdf", "rb") as file:
                st.download_button(
                    "📥 Download Complaint PDF",
                    data=file,
                    file_name="complaint.pdf",
                    mime="application/pdf"
                )

        else:
            st.warning("Please describe the issue.")

# ==========================================================
# AI CHAT ASSISTANT
# ==========================================================
if page == "🤖 Ask Smart Bharat AI":

    st.header("🤖 Smart Bharat AI Assistant")

    st.write("Ask any question related to Government Services in India.")

    user_question = st.text_area(
        "Ask your question",
        placeholder="Example: How to apply for Passport? What documents are required for PAN Card?"
    )

    if st.button("💬 Ask AI"):

        if user_question:

            prompt = f"""
You are Smart Bharat AI.

Answer ONLY in {language}.

The user is asking about Indian Government services.

Question:
{user_question}

Give the answer in Markdown.

Include:

## 📌 Overview

## 📄 Documents Required

## 📝 Steps

## 🌐 Official Website

Keep the answer simple and citizen-friendly.
"""

            with st.spinner("Thinking..."):
                answer = ask_gemini(prompt)

            st.success("✅ Answer Generated")

            with st.container(border=True):
                st.markdown(answer)

        else:
            st.warning("Please enter a question.")

# ==========================================================
# FOOTER
# ==========================================================
st.markdown("---")

st.markdown(
"""
<div style="
text-align:center;
padding:25px;
background:linear-gradient(90deg,#FF9933,#138808);
border-radius:15px;
color:white;
margin-top:30px;
box-shadow:0px 5px 15px rgba(0,0,0,0.2);
">

<h2>🇮🇳 Smart Bharat AI</h2>

<p style="font-size:18px;">
Empowering Citizens with AI-Powered Governance
</p>

<hr style="border:1px solid rgba(255,255,255,0.3);">

<p>
🤖 Powered by <b>Google Gemini AI</b>
</p>

<p>
🏛 Government Scheme Finder | 📢 Complaint Generator | 🌍 Multi-Language Support
</p>



</div>
""",
unsafe_allow_html=True
)