import streamlit as st
from generator import TestCaseGenerator
import json

# Page Config
st.set_page_config(
    page_title="Local LLM TestCase Generator",
    page_icon="🧪",
    layout="wide"
)

# Initialize Logic
if 'generator' not in st.session_state:
    st.session_state.generator = TestCaseGenerator(model_name="llama3.2")

# Header
st.title("🧪 Local LLM TestCase Generator")
st.markdown("Powered by **Ollama** and **llama3.2** running locally.")

# Input Section
with st.container():
    user_input = st.text_area("Describe the feature or scenario to test:", height=150, placeholder="e.g. User should be able to reset their password via email link...")
    generate_btn = st.button("Generate Test Cases", type="primary")

# Output Section
if generate_btn and user_input:
    with st.spinner("Generating test cases... (This uses your local GPU/CPU)"):
        try:
            results = st.session_state.generator.generate_test_cases(user_input)
            
            if results and "error" in results[0]:
                st.error(f"Error: {results[0]['error']}")
            else:
                st.success(f"Generated {len(results)} Test Cases!")
                
                # Display as Expanders
                for tc in results:
                    with st.expander(f"{tc.get('id', 'TC')} - {tc.get('title', 'Untitled')}", expanded=True):
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            st.markdown(f"**Description:** {tc.get('description')}")
                            st.markdown("**Steps:**")
                            for idx, step in enumerate(tc.get('steps', []), 1):
                                st.markdown(f"{idx}. {step}")
                        with col2:
                            st.markdown(f"**Priority:** `{tc.get('priority')}`")
                            st.markdown(f"**Expected:** {tc.get('expected_result')}")
                            if tc.get('preconditions'):
                                st.info(f"Preconditions: {tc.get('preconditions')}")

                # Download Button
                json_str = json.dumps(results, indent=2)
                st.download_button(
                    label="Download JSON",
                    data=json_str,
                    file_name="test_cases.json",
                    mime="application/json"
                )

        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")
