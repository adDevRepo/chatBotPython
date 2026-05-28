from app.brain.intents import detect_intent
from app.brain.responses import RESPONSES


def get_chatbot_response(message):

    intent = detect_intent(message)

    return RESPONSES[intent]