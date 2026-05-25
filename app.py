import streamlit as st

from pipeline import run_pipeline

from pdf_export import create_pdf


# PAGE CONFIG

st.set_page_config(
    page_title="ResearchMind AI",
    page_icon="🔬",
    layout="wide"
)


# CUSTOM CSS

st.markdown("""
<style>

.stApp {
    background-color: #0f1117;
    color: white;
}

.block-container {
    padding-top: 2rem;
}

.big-title {
    font-size: 48px;
    font-weight: bold;
}

.small-text {
    color: #9ca3af;
    font-size: 18px;
}

.agent-card {
    background: #1a1d24;
    padding: 18px;
    border-radius: 14px;
    margin-bottom: 12px;
    border: 1px solid #2c313c;
}

.metric-box {
    background: #1a1d24;
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    border: 1px solid #2c313c;
}

.stButton>button {
    width: 100%;
    background: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# HERO SECTION

st.markdown("""
<div class="big-title">
🔬 ResearchMind AI
</div>

<div class="small-text">
Advanced Multi-Agent Research System
</div>
""", unsafe_allow_html=True)

st.divider()


# INPUT

topic = st.text_input(
    "Enter Research Topic",
    placeholder="AI Agents in 2026"
)


# RUN PIPELINE

if st.button("🚀 Run AI Research Pipeline"):

    if topic.strip() == "":
        st.warning("Please enter a topic")
        st.stop()

    progress = st.progress(0)

    status = st.empty()

    with st.spinner("AI Agents Working..."):

        progress.progress(10)
        status.write("🧠 Planner Agent Running...")

        result = run_pipeline(topic)

        progress.progress(100)

        status.write("✅ Research Completed")

    st.success("Research Completed Successfully")


    # METRICS

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
        <div class="metric-box">
            <h2>{len(result['sources'])}</h2>
            <p>Sources Found</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-box">
            <h2>{len(result['logs'])}</h2>
            <p>Agent Logs</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-box">
            <h2>AI</h2>
            <p>Multi-Agent System</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()


    # AGENT LOGS

    st.subheader("🤖 Agent Workflow")

    for log in result["logs"]:

        st.markdown(f"""
        <div class="agent-card">
            {log}
        </div>
        """, unsafe_allow_html=True)

    st.divider()


    # TABS

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📌 Research Plan",
        "🔎 Search Results",
        "📝 Final Report",
        "🧐 Critic Feedback",
        "✨ Improved Report"
    ])


    # TAB 1

    with tab1:
        st.markdown(result["plan"])


    # TAB 2

    with tab2:
        st.markdown(result["search_results"])


    # TAB 3

    with tab3:
        st.markdown(result["report"])


    # TAB 4

    with tab4:
        st.markdown(result["feedback"])


    # TAB 5

    with tab5:

        st.markdown(result["improved_report"])


        # PDF DOWNLOAD

        pdf_file = create_pdf(
            result["improved_report"]
        )

        with open(pdf_file, "rb") as f:

            st.download_button(
                "⬇ Download PDF Report",
                f,
                file_name="research_report.pdf",
                mime="application/pdf"
            )