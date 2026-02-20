import streamlit as st
import json
import pandas as pd

st.set_page_config(page_title="Code Rationale Labs", layout="wide")

st.title("🧪 Code Rationale Labs: LLM Benchmark Dashboard")
st.markdown("""
This dashboard displays the results of controlled experiments comparing different LLMs on logic, finance, and coding tasks.
""")

@st.cache_data
def load_data():
    if os.path.exists('data/final_report.json'):
        with open('data/final_report.json', 'r') as f:
            return json.load(f)
    return []

import os
data = load_data()

if not data:
    st.warning("No data found. Run `python main.py` first.")
else:
    # Summary Metrics
    winners = [d['evaluation']['winner'] for d in data]
    st.sidebar.header("Summary")
    st.sidebar.write(f"Total Tests: {len(data)}")
    
    # Detail View
    selected_id = st.selectbox("Select a Prompt to see details", [d['prompt_id'] for d in data])
    
    detail = next(d for d in data if d['prompt_id'] == selected_id)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(f"Model A: {detail['model_a']}")
        st.info(detail['responses'][detail['model_a']])
        st.metric("Score", detail['evaluation']['score_a'])

    with col2:
        st.subheader(f"Model B: {detail['model_b']}")
        st.success(detail['responses'][detail['model_b']])
        st.metric("Score", detail['evaluation']['score_b'])

    st.divider()
    st.header("⚖️ Judge Rationale")
    st.write(f"**Winner:** {detail['evaluation']['winner']}")
    st.write(detail['evaluation']['rationale'])
