def load_prompt(file_path):
    with open(file_path, "r") as f:
        return f.read()

system_prompt = load_prompt("prompts/system_prompt.txt")
career_prompt = load_prompt("prompts/career_prompt.txt")

def build_prompt(user_input):
    return system_prompt + "\n" + career_prompt.format(user_input=user_input)