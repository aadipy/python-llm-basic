def manage_context(history, max_messages=6):
    return history[-max_messages:]

history = [
    {"role": "user", "content": "Explain REST APIs"},
    {"role": "assistant", "content": "REST is an architectural style."},
    {"role": "user", "content": "Explain SOAP"},
    {"role": "assistant", "content": "SOAP is a protocol."},
    {"role": "user", "content": "What is JSON?"},
    {"role": "assistant", "content": "JSON is a data format."},
    {"role": "user", "content": "Explain HTTP status codes"},
    {"role": "assistant", "content": "HTTP codes indicate request results."},
]

recent_history = manage_context(history, max_messages=3)

print("Length of history:", len(history))  # Output: 8
print("Length of recent history:", len(recent_history))  # Output: 3
for entry in recent_history:
    print(f"{entry['role']}: {entry['content']}")