from html import escape
import requests
import streamlit as st
import streamlit.components.v1 as components

BACKEND_URL = "http://localhost:8001"

st.set_page_config(
    page_title="Vestaff RAG Assistant",
    page_icon="🤖",
    layout="centered",
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Main App Shell Styling
st.markdown(
    """
<style>
.stApp{
    background:#0b0f19;
    color:#e5e7eb;
}
.block-container{
    max-width:860px;
    padding-top:2rem;
    padding-bottom:3rem;
}
.title{
    text-align:center;
    font-size:50px;
    font-weight:900;
    color:#ffffff;
    margin-bottom:6px;
}
.subtitle{
    text-align:center;
    color:#9ca3af;
    font-size:17px;
    margin-bottom:28px;
}
textarea{
    background:#111827 !important;
    color:white !important;
    border-radius:14px !important;
    font-size:17px !important;
    padding:14px !important;
}
div.stButton > button{
    width:45%;
    margin:auto;
    display:block;
    height:44px;
    border-radius:12px;
    background:#1f2937;
    color:white;
    border:1px solid #374151;
    font-size:16px;
    font-weight:600;
}
div.stButton > button:hover{
    background:#111827;
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown("<div class='title'>Vestaff RAG Assistant</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Ask questions about the AWS Customer Agreement</div>", unsafe_allow_html=True)

def ask_question(question: str):
    response = requests.post(
        f"{BACKEND_URL}/ask",
        json={"question": question},
        timeout=120,
    )
    response.raise_for_status()
    return response.json()

def get_analytics():
    try:
        response = requests.get(f"{BACKEND_URL}/analytics", timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception:
        return {}

question = st.text_area(
    "Your Question",
    placeholder="Ask anything about the AWS Customer Agreement...",
    height=110,
)

ask = st.button("Send", use_container_width=False)

if ask:
    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()
    try:
        result = ask_question(question)
        st.session_state.chat_history.append(
            {
                "question": question,
                "result": result,
            }
        )
    except requests.exceptions.ConnectionError:
        st.error("Backend is not running on http://localhost:8001")
        st.stop()
    except Exception as error:
        st.error(str(error))
        st.stop()

# Fetch global analytics once per rerun
analytics = get_analytics()
average_latency = analytics.get("average_response_time", 0)
success_rate = analytics.get("success_rate", 0)
total_questions = analytics.get("total_questions", 0)

# Shared Component CSS
component_style = """
<style>
body{
    margin:0;
    background:#0b0f19;
    color:#e5e7eb;
    font-family:Inter,system-ui,sans-serif;
}
.user{
    background:#1f2937;
    color:white;
    padding:14px 18px;
    border-radius:18px;
    width:fit-content;
    max-width:80%;
    margin-left:auto;
    margin-bottom:18px;
    font-size:16px;
    line-height:1.6;
    word-wrap:break-word;
}
.assistant{
    background:#111827;
    border:1px solid #2f3948;
    border-radius:18px;
    padding:22px;
    margin-bottom:30px;
}
.section{
    font-size:17px;
    font-weight:700;
    color:white;
    margin-bottom:10px;
    margin-top:18px;
}
.text{
    color:#d1d5db;
    font-size:15px;
    line-height:1.8;
    white-space:pre-wrap;
}
.context{
    margin-top:10px;
    background:#0b1220;
    border:1px solid #2d3748;
    border-radius:12px;
    padding:14px;
    max-height:180px;
    overflow-y:auto;
    white-space:pre-wrap;
    font-size:14px;
    color:#cbd5e1;
}
.metrics{
    display:flex;
    gap:12px;
    flex-wrap:wrap;
    margin-top:12px;
}
.metric{
    background:#1b2433;
    padding:12px 18px;
    border-radius:12px;
    border:1px solid #2f3948;
    font-size:14px;
}
</style>
"""

# Render History
for chat in st.session_state.chat_history:
    escaped_question = escape(chat["question"])
    result = chat["result"]
    
    answer = escape(result.get("answer", ""))
    source = escape(str(result.get("source_section", "AWS_Customer_Agreement.pdf")))
    page = result.get("source_page", "-")
    response_time = result.get("response_time_seconds", 0)
    retrieved_chunk = escape(result.get("retrieved_chunk", "No retrieved context available."))
    
    html = f"""
    {component_style}
    <div class="user">
        {escaped_question}
    </div>
    <div class="assistant">
        <div class="section">Answer</div>
        <div class="text">{answer}</div>
        
        <div class="section">Source</div>
        <div class="text">{source}<br>Page {page}</div>
        
        <div class="section">Retrieved Context</div>
        <div class="context">{retrieved_chunk}</div>
        
        <div class="section">Performance</div>
        <div class="metrics">
            <div class="metric">Response Time<br><b>{response_time} sec</b></div>
        </div>
    </div>
    """
    
    components.html(html, height=700, scrolling=True)

# Analytics Dashboard Setup
st.markdown("---")
st.subheader("Analytics Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Questions",
    total_questions,
)

col2.metric(
    "Average Latency",
    f"{average_latency} sec",
)

col3.metric(
    "Success Rate",
    f"{success_rate}%",
)