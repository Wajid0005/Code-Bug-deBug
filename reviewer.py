with open("sample_code/test.py", "r") as f:
    code = f.read()

#print(code)

with open("prompts/prompts.txt", "r") as f:
    prompt = f.read()

final_prompt = prompt.format(code = code)

print(final_prompt)