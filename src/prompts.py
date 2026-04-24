def get_prompt(code, mode):
    if mode == "Beginner":
        return f"Explain the following code in very simple terms for a beginner:\n\n{code}"

    elif mode == "Detailed":
        return f"Give a detailed technical explanation of the following code:\n\n{code}"

    elif mode == "Bugs":
        return f"Find bugs and issues in the following code and suggest fixes:\n\n{code}"

    elif mode == "Optimize":
        return f"Optimize the following code and explain improvements:\n\n{code}"

    return code