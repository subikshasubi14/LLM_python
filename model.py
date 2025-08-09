from litellm import completion

question = "define tajmahal"
response = completion(
    model="ollama/llama3.2:1b",
    messages=[{"content": question, "role": "user"}],
    api_base="http://localhost:11434"
)

print(response)