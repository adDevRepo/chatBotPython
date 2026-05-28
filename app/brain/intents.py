def detect_intent(message):

    message = message.lower()

    if "bonjour" in message:
        return "hello"

    if "ça va" in message:
        return "how_are_you"

    if "bye" in message:
        return "bye"

    return "unknown"