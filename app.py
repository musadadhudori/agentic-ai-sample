import streamlit as st
import os
from dotenv import load_dotenv
from agent import run_agent_flow

# Page Config
st.set_page_config(page_title="Agentic AI Planner", page_icon="🤖", layout="wide")

# Styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #1e1e2f 0%, #2d2d44 100%);
        color: #ffffff;
    }
    .stButton>button {
        background-color: #6c5ce7;
        color: white;
        border-radius: 10px;
        padding: 0.5rem 2rem;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #a29bfe;
        transform: translateY(-2px);
    }
    .stTextInput>div>div>input {
        background-color: #3d3d5c;
        color: white;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("🤖 Agentic AI Planner (Gemini)")
st.subheader("Autonomous Multi-step Planning & Execution")

# Sidebar for Config
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter Gemini API Key", type="password")
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
    
    st.info("This agent uses a 'Plan-and-Execute' strategy to break down complex tasks into manageable steps.")

# Main Interface
user_goal = st.text_area("What would you like the AI to do?", placeholder="e.g. Calculate the result of (56 * 12) + 4 and then tell me how many letters are in that result as a word.")

if st.button("Start Planning"):
    if not os.environ.get("GOOGLE_API_KEY"):
        st.error("Please provide a Gemini API Key in the sidebar.")
    elif not user_goal:
        st.warning("Please enter a goal.")
    else:
        # Create a container for the planning process
        st.markdown("🔍 **Analisis & Rencana Agen:**")
        # We use a container that accumulates content or shows current status
        process_container = st.container()
        
        with st.status("Solving Complexity...", expanded=True) as status:
            try:
                # Setup stdout redirection
                from callbacks import StreamlitCallbackHandler
                import contextlib
                
                output_handler = StreamlitCallbackHandler(process_container)
                
                with contextlib.redirect_stdout(output_handler):
                    # Use Prefect flow instead of direct invoke
                    response = run_agent_flow(user_goal)
                
                st.success("Task Completed!")
                
                # Handling response professionally
                if isinstance(response, dict):
                    final_output = response.get("output", "No output found.")
                    steps = response.get("intermediate_steps", [])
                    
                    if steps:
                        with st.expander("📌 Detailed Execution Steps", expanded=False):
                            for i, step in enumerate(steps):
                                st.markdown(f"**Step {i+1}:** {step}")
                else:
                    final_output = response

                st.markdown("---")
                st.container().info(f"### 🏁 Final Result\n\n{final_output}")
                
                # Add a download button for the result
                st.download_button("Download Result", final_output, file_name="ai_result.txt")
                
            except Exception as e:
                st.error(f"Error: {e}")
            
            status.update(label="Process Finished", state="complete", expanded=False)

st.divider()
st.caption("Built with LangChain, Gemini, and Streamlit.")
