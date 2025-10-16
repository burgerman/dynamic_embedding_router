# Main entry point for the Dynamic RAG Agent.
from der_tools.agent import run_agent

def main():
    """
    The main function that orchestrates the agent's workflow.
    """
    # 1. Get the user's query
    user_query = input("Please enter your query: ")

    # 2. Run the agent workflow
    final_answer = run_agent(user_query)

    # 3. Print the final answer
    print("\nFinal Answer:")
    print(final_answer)

if __name__ == "__main__":
    main()