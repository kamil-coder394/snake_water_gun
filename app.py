from flask import Flask, render_template, request, jsonify
import random
import streamlit as st

app = Flask(__name__)

def game(user):
    options = ['snake', 'water', 'gun']
    computer = random.choice(options)

    if user == computer:
        result = "Draw 🤝"
    elif (user == 'snake' and computer == 'water') or \
         (user == 'water' and computer == 'gun') or \
         (user == 'gun' and computer == 'snake'):
        result = "You Win 🎉"
    else:
        result = "You Lose 😢"

    return computer, result

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/play', methods=['POST'])
def play():
    data = request.get_json()
    user_choice = data['choice']
    computer, result = game(user_choice)

    return jsonify({
        'user': user_choice,
        'computer': computer,
        'result': result
    })

if __name__ == '__main__':
    app.run(debug=False)

