import json
import numpy as np
import pickle
import nltk
from nltk.stem import WordNetLemmatizer
import os
import sys

# Suppress TensorFlow warnings and redirect stdout to avoid Windows flush error
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
import tensorflow as tf
tf.get_logger().setLevel('ERROR')

from tensorflow.keras.models import load_model
import random

lemmatizer = WordNetLemmatizer()

# Load trained model and data
model = load_model('models/chatbot_model.h5', compile=False)
intents = json.load(open('data/intents.json', encoding='utf-8'))
words = pickle.load(open('models/words.pkl', 'rb'))
classes = pickle.load(open('models/classes.pkl', 'rb'))

def clean_up_sentence(sentence):
    """Tokenize and lemmatize the sentence"""
    sentence_words = nltk.word_tokenize(sentence)
    sentence_words = [lemmatizer.lemmatize(word.lower()) for word in sentence_words]
    return sentence_words

def bag_of_words(sentence):
    """Convert sentence to bag of words"""
    sentence_words = clean_up_sentence(sentence)
    bag = [0] * len(words)
    for w in sentence_words:
        for i, word in enumerate(words):
            if word == w:
                bag[i] = 1
    return np.array(bag)

def predict_class(sentence):
    """Predict the intent class"""
    bow = bag_of_words(sentence)
    res = model.predict(np.array([bow]), verbose=0)[0]
    ERROR_THRESHOLD = 0.25

    results = [[i, r] for i, r in enumerate(res) if r > ERROR_THRESHOLD]
    results.sort(key=lambda x: x[1], reverse=True)

    return_list = []
    for r in results:
        return_list.append({'intent': classes[r[0]], 'probability': str(r[1])})
    return return_list

def get_response(intents_list, intents_json):
    """Get response based on predicted intent"""
    if len(intents_list) == 0:
        return "I'm not sure I understand. Can you rephrase that?"

    tag = intents_list[0]['intent']
    list_of_intents = intents_json['intents']

    for i in list_of_intents:
        if i['tag'] == tag:
            result = random.choice(i['responses'])
            break
    return result

def chatbot_response(text):
    """Main function to get chatbot response"""
    ints = predict_class(text)
    res = get_response(ints, intents)
    return res

# Test the chatbot
if __name__ == "__main__":
    print("Mi Camp Chatbot is running! (Type 'quit' to exit)")
    while True:
        message = input("You: ")
        if message.lower() == "quit":
            break
        response = chatbot_response(message)
        print(f"Bot: {response}")
