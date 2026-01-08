import pickle
import json
import random

model = pickle.load(open('model/chatbot_model.pkl', 'rb'))
vectorizer = pickle.load(open('model/vectorizer.pkl', 'rb'))

with open('data/intents.json') as file:
    intents = json.load(file)

def get_response(user_input):
    X = vectorizer.transform([user_input])
    tag = model.predict(X)[0]

    for intent in intents['intents']:
        if intent['tag'] == tag:
            return random.choice(intent['responses'])

    return "Sorry, I didn't understand that."
