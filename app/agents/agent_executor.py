def execute_agent(agent, user_query):
    try:
        return agent.run(user_query)
    except Exception as e:
        return f"Agent Error: {e}"
