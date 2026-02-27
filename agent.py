from openai import OpenAI

client = OpenAI(
    api_key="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",
    base_url="https://openrouter.ai/api/v1"
)

# Decision function
def detect_task(user_input):

    user_input = user_input.lower()

    if "write" in user_input or "code" in user_input:
        return "code_generation"

    elif "error" in user_input or "debug" in user_input:
        return "debugging"

    elif "explain" in user_input:
        return "explanation"

    else:
        return "general"


# Agent brain
def developer_agent(user_input):

    task = detect_task(user_input)

    system_prompt = f"""
    You are an AI Developer Assistant Agent.

    Current task type: {task}

    Respond appropriately based on task.
    Be clear and professional.
    """

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )

    return task, response.choices[0].message.content


# Run loop
while True:

    user_input = input("\nAsk Developer Agent: ")

    if user_input.lower() == "exit":
        break

    task, result = developer_agent(user_input)

    print("\nTask detected:", task)
    print("\nAgent:", result)