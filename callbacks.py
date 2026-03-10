import streamlit as st
import sys
import io
import re

class StreamlitCallbackHandler:
    def __init__(self, container):
        self.container = container
        self.text = ""

    def write(self, data):
        # Remove ANSI escape sequences
        clean_data = re.sub(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])', '', data)
        
        # Filter for meaningful parts
        if "steps=[" in clean_data:
            # Extract steps from the plan
            steps_match = re.search(r'steps=\[(.*)\]', clean_data, re.DOTALL)
            if steps_match:
                steps_text = steps_match.group(1)
                # Clean up the step objects to just text
                steps = re.findall(r"value='([^']*)'", steps_text)
                self.container.markdown("#### 📋 Rencana Kerja AI:")
                for i, s in enumerate(steps):
                    self.container.markdown(f"{i+1}. {s}")
                self.container.markdown("---")
        
        elif "Action:" in clean_data:
            # Extract tool action
            action = clean_data.split("Action:")[1].split("\n")[0].strip()
            self.container.info(f"⚙️ **Mengeksekusi:** {action}")
            
        elif "Final Answer:" in clean_data:
            # We skip this as it's handled by the final response in app.py
            pass
            
        # Optional: showing other meaningful logs briefly
        elif "Entering new" in clean_data and "chain" in clean_data:
            pass # Skip technical chain entries

    def flush(self):
        pass
