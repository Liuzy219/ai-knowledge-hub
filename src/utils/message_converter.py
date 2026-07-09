def to_openai_message(message):
    return [{
        "role": item.role,
        "content": item.content
    }
    for item in message
    
    ]