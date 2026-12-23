def bot(msg):
    msg = msg.lower()
    if "hello" in msg or "hi" in msg:
        return "Hello! How can I help you?"
    if "price" in msg:
        return "Our prices start at 100 shekels"
    if "name" in msg:
        return "My name is Bot"
    if "how are you" in msg:
        return "I am fine, thank you!"
    if "bye" in msg:
        return "Goodbye!"
    return "I don't understand, try again"

while True:
    msg = input("You: ")
    print("Bot:", bot(msg))
    if "bye" in msg.lower():
        break
