# Build and Read LLM Requests
    ## Builds the chat reqfrom dict & list. Then, it returns/pulls the ans out of the resp from API.
    ## The response is hard-coded so the example runs without an API key.

# build_messages() function creates the conversation format:
def build_messages(question: str, history: list[dict] | None = None,
                   *, system: str = "You are a helpful assistant.") -> list[dict]:
    msgs = [{"role": "system", "content": system}]
    msgs.extend(history or [])
    msgs.append({"role": "user", "content": question})
    return msgs

# combines the messages with model settings
    # temperature, controls randomness of the output.
    # model, identifies the selected LLM.
settings = {"model": "gpt-6-luna", "temperature": 0.2}
request = {"messages": build_messages("What is RAG?"), **settings}
print(len(request["messages"]), "messages for", request["model"])

# hardCoded resp structure simulatin an API response.
response = {
    "choices": [{"message": {"role": "assistant",
                             "content": "RAG retrieves documents and adds them to the prompt."}}],
    "usage": {"prompt_tokens": 21, "completion_tokens": 11, "total_tokens": 32},
}

# Extraction of Data from the response
answer = response["choices"][0]["message"]["content"]
tokens = response.get("usage", {}).get("total_tokens", 0)
print(answer)
print("tokens used:", tokens)