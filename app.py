import streamlit as st
from dotenv import load_dotenv
from models import IssueReport, Department, Urgency
from ai_service import IssueClassifierService, AIClassificationError

load_dotenv()

st.set_page_config(page_title="Kebele Connect", page_icon="🏛️", layout="centered")

if "history" not in st.session_state:
    st.session_state.history = []


@st.cache_resource
def get_classifier():
    return IssueClassifierService()


st.title("🏛️ Kebele Connect")
st.caption("AI-Assisted Municipal Utility & Issue Router")

tab_report, tab_history = st.tabs(["Report an Issue", "My Reports"])

with tab_report:
    with st.form("issue_form"):
        description = st.text_area(
            "Describe the issue",
            placeholder="e.g. There has been no water supply on our street for 3 days...",
            height=120,
        )
        submitted = st.form_submit_button("Submit Report")

    if submitted:
        if not description.strip():
            st.error("Please describe the issue before submitting.")
        else:
            with st.spinner("Classifying your report..."):
                try:
                    classifier = get_classifier()
                    result = classifier.classify(description)
                    report = IssueReport(
                        description=description,
                        department=Department(result["department"]),
                        urgency=Urgency(result["urgency"]),
                        summary=result["summary"],
                    )
                    st.session_state.history.append(report)
                    st.success(f"Report submitted — Reference ID: **{report.reference_id}**")
                    st.json(report.to_display_dict())
                except AIClassificationError as e:
                    st.error(f"AI service error: {e}")
                except Exception as e:
                    st.error(f"Unexpected error: {e}")

with tab_history:
    if not st.session_state.history:
        st.info("No reports submitted yet this session.")
    else:
        for report in reversed(st.session_state.history):
            with st.expander(f"{report.reference_id} — {report.department.value}"):
                st.json(report.to_display_dict())
                st.caption(f"Original description: {report.description}")
