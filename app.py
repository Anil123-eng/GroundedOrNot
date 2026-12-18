"""Streamlit interface for the Grounded or Not claim checker."""

import streamlit as st

from grounded_or_not import check_answer


st.set_page_config(page_title="Grounded or Not", page_icon="🔎", layout="centered")
st.title("Grounded or Not")
st.write("Check how well an AI-generated answer is supported by a reference policy.")

policy = st.text_area(
    "Reference Policy",
    height=220,
    placeholder="Paste the reference policy here...",
)
answer = st.text_area(
    "AI-Generated Answer",
    height=180,
    placeholder="Paste the answer to check here...",
)

if st.button("Check Answer", type="primary"):
    if not policy.strip() or not answer.strip():
        st.warning("Enter both a reference policy and an AI-generated answer.")
    else:
        results = check_answer(policy, answer)
        if not results:
            st.info("No claims were found in the answer.")
        else:
            st.subheader("Claim results")
            for index, result in enumerate(results, start=1):
                st.markdown(f"**Claim {index}: {result.claim}**")
                st.write(f"Verdict: **{result.verdict.value}**")
                st.write(f"Explanation: {result.explanation}")
                st.write(f"Policy evidence: {result.evidence or 'None found'}")
                if index < len(results):
                    st.divider()
