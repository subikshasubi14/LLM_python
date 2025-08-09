from model import completion

question = "define tajmahal"
response_stream = completion(
    model="ollama/llama3.2:1b",
    messages=[{"content": question, "role": "user"}],
    api_base="http://localhost:11434",
    stream=True
)

for chunk in response_stream:
    if chunk is not None:
        print(chunk.choices[0].message.content)