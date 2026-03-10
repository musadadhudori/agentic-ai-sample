from agent import run_agent_flow

def main():
    print("Welcome to the Agentic AI Planner (Powered by Gemini & Prefect)")
    print("-" * 50)
    
    while True:
        user_input = input("\nWhat is your goal? (type 'exit' to quit): ")
        if user_input.lower() == 'exit':
            break
            
        try:
            print("\nPlanning and executing via Prefect...")
            response = run_agent_flow(user_input)
            final_output = response.get("output") if isinstance(response, dict) else response
            print(f"\nFinal Result: {final_output}")
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
