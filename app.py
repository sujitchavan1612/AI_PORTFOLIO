import streamlit as st
from crew_setup import run_portfolio_design, run_portfolio_code
from PyPDF2 import PdfReader

st.set_page_config(
    page_title="Resume → Portfolio Builder",
    layout="wide",
    page_icon="📄"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 3rem;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header"><h1>📄 Resume → Portfolio Builder</h1><p>Upload your resume and get a full HTML/CSS/JS portfolio generated automatically!</p></div>', unsafe_allow_html=True)

# Instructions
with st.expander("💡 How to use"):
    st.markdown("""
    1. **Upload your resume PDF**
    2. **Click "Generate Portfolio Mockup"**
    3. **Preview the design**
    4. **Approve** to generate production-ready code
    5. **Download your portfolio HTML**
    """)

# Upload resume
uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])

if uploaded_file:
    reader = PdfReader(uploaded_file)
    text_content = ""
    for page in reader.pages:
        text_content += page.extract_text() + "\n"

    st.session_state["resume_text"] = text_content

# STEP 1 — Generate Portfolio Mockup
col1, col2 = st.columns([3, 1])
with col1:
    generate_btn = st.button("📄 Generate Portfolio Mockup", type="primary")
with col2:
    if st.button("🔄 Clear All"):
        st.session_state.clear()
        st.rerun()

if generate_btn:
    if "resume_text" not in st.session_state or not st.session_state["resume_text"].strip():
        st.error("⚠️ Please upload a resume PDF first")
    else:
        with st.spinner("🎨 Designer agent is creating your portfolio mockup..."):
            try:
                portfolio_mock = run_portfolio_design(st.session_state["resume_text"])
                st.session_state["portfolio_mock"] = portfolio_mock
                st.session_state["final_code"] = None
                st.success("✅ Mockup generated!")
            except Exception as e:
                st.error(f"❌ Error generating mockup: {str(e)}")

# SHOW PORTFOLIO MOCKUP
if "portfolio_mock" in st.session_state and st.session_state["portfolio_mock"]:
    st.markdown("---")
    st.subheader("🎨 Portfolio Mockup Preview")
    
    try:
        st.components.v1.html(
            st.session_state["portfolio_mock"],
            height=600,
            scrolling=True
        )
    except Exception as e:
        st.error(f"Error rendering mockup: {str(e)}")
        st.code(st.session_state["portfolio_mock"], language="html")
    
    st.markdown("---")
    st.subheader("Do you want to generate the full portfolio code?")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("👍 Yes, generate full code", type="primary"):
            with st.spinner("💻 Coder agent is generating full portfolio code..."):
                try:
                    final_code = run_portfolio_code(st.session_state["portfolio_mock"])
                    st.session_state["final_code"] = final_code
                    st.success("✅ Code generated!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error generating code: {str(e)}")
    
    with col2:
        if st.button("🔁 No, regenerate mockup"):
            with st.spinner("🎨 Regenerating mockup..."):
                try:
                    new_mock = run_portfolio_design(st.session_state["resume_text"])
                    st.session_state["portfolio_mock"] = new_mock
                    st.session_state["final_code"] = None
                    st.success("✅ New mockup generated!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Error regenerating: {str(e)}")

# STEP 2 — Show final portfolio code
if "final_code" in st.session_state and st.session_state["final_code"]:
    st.markdown("---")
    st.subheader("💻 Final Portfolio Code (HTML + CSS + JS)")
    
    st.download_button(
        label="📥 Download HTML File",
        data=st.session_state["final_code"],
        file_name="portfolio.html",
        mime="text/html"
    )
    
    st.code(st.session_state["final_code"], language="html")
    
    st.markdown("---")
    st.subheader("🔍 Live Preview")
    
    try:
        st.components.v1.html(
            st.session_state["final_code"],
            height=600,
            scrolling=True
        )
    except Exception as e:
        st.error(f"Error rendering preview: {str(e)}")
