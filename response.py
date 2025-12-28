def get_response(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! I am a helpful assistant. How can I assist you today?"
    
    elif "price" in message:
        return "This is a educational project, we don't have products for sale."
    
    elif "help" in message: 
        return "Sure! Please let me know what you need help with."
    
    elif "hours" in message:
        return "I'm available 24/7 to assist you."
    
    else: 
        return "I'm sorry, I didn't understand that. Could you please rephrase?"
