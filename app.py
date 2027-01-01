import os
import streamlit as st
from anthropic import Anthropic

st.set_page_config(page_title="AI QA Test Case Generator", page_icon="🧪", layout="wide")

st.title("🧪 AI QA Test Case Generator")
st.caption("Turn software requirements into structured test scenarios with Claude.")

with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input(
        "Anthropic API key",
        value=os.getenv("ANTHROPIC_API_KEY", ""),
        type="password",
        help="Your key is used only for this session. Do not commit it to GitHub."
    )
    model = st.selectbox(
        "Claude model",
        ["claude-3-5-haiku-latest", "claude-3-7-sonnet-latest"],
        index=0
    )
    st.info("Add your API key here to generate test cases. The app does not store it.")

requirement = st.text_area(
    "Paste a user story or requirement",
    height=220,
    placeholder="Example: As a registered user, I want to reset my password using my email address..."
)

col1, col2 = st.columns(2)
with col1:
    platform = st.selectbox("Application type", ["Web", "Mobile", "API", "Desktop", "Other"])
with col2:
    depth = st.selectbox("Test coverage", ["Standard", "Detailed", "Comprehensive"])

extra_context = st.text_input(
    "Optional context",
    placeholder="e.g. User must be logged in; supported browsers are Chrome and Firefox"
)

if st.button("Generate test cases", type="primary", use_container_width=True):
    if not requirement.strip():
        st.warning("Please enter a requirement first.")
    elif not api_key.strip():
        st.warning("Please enter your Anthropic API key in the sidebar.")
    else:
        prompt = f"""
You are an experienced software QA engineer.
Create a practical, traceable test suite from the requirement below.

Application type: {platform}
Coverage level: {depth}
Additional context: {extra_context or "None"}

Requirement:
{requirement}

Return:
1. A short requirement summary.
2. Assumptions and questions where the requirement is unclear.
3. Test cases in a Markdown table with columns:
   ID, Scenario, Preconditions, Test Steps, Expected Result, Priority, Type.
4. Include positive, negative, boundary, validation, and relevant security/accessibility
   scenarios where appropriate. Do not invent unsupported business rules; label assumptions.
5. A short list of potential requirement gaps.

Make the steps specific and actionable. Avoid duplicate test cases.
"""
        try:
            with st.spinner("Claude is analysing the requirement..."):
                client = Anthropic(api_key=api_key)
                response = client.messages.create(
                    model=model,
                    max_tokens=4000,
                    messages=[{"role": "user", "content": prompt}]
                )
                result = "\n".join(
                    block.text for block in response.content if getattr(block, "type", "") == "text"
                )
            st.subheader("Generated QA test suite")
            st.markdown(result)
            st.download_button(
                "Download test suite (.md)",
                data=result,
                file_name="generated_test_cases.md",
                mime="text/markdown"
            )
        except Exception as exc:
            st.error(f"Could not generate test cases: {exc}")
            st.caption("Check your API key, model availability, and internet connection.")

st.divider()
st.caption("Built as an open-source learning project for AI-assisted software quality assurance.")
