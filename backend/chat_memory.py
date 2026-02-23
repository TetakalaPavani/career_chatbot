def build_prompt(history, user_input):
    conversation = ""
    for msg in history:
        conversation += f"{msg['role']}: {msg['content']}\n"

    conversation += f"user: {user_input}\nassistant:"
    return conversation