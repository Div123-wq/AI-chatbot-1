from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '').lower()
    
    # Simple rule-based chatbot logic
    if 'hello' in user_message or 'hi' in user_message:
        response = "Hello! I am your AI assistant. How can I help you today?"
    elif 'how are you' in user_message:
        response = "I'm doing great, thank you for asking! How about you?"
    elif 'time' in user_message:
        from datetime import datetime
        response = f"The current time is {datetime.now().strftime('%H:%M:%S')}."
    elif 'fact' in user_message or 'life' in user_message:
        import random
        facts = [
            "The heart of a shrimp is located in its head.",
            "A snail can sleep for three years.",
            "Sloths can hold their breath longer than dolphins.",
            "Life is 10% what happens to you and 90% how you react to it.",
            "The longest life span of a human ever recorded was 122 years and 164 days.",
            "Your brain is more active when you are sleeping than when you are watching TV.",
            "The average person spends about 6 months of their life waiting for red lights to turn green."
        ]
        response = random.choice(facts)
    elif 'joke' in user_message:
        response = "Why don't scientists trust atoms? Because they make up everything!"
    elif 'who are you' in user_message:
        response = "I am VoiceAI, a premium AI assistant designed to help you with voice and text interactions."
    elif 'help' in user_message:
        response = "I can tell you the time, share interesting facts, tell jokes, or just chat! Try saying 'tell me a fact'."
    elif 'bye' in user_message or 'goodbye' in user_message:
        response = "Goodbye! Have a wonderful day!"
    else:
        # Try to find information on Wikipedia
        try:
            import wikipedia
            # Remove common conversational fillers
            query = user_message.replace('what is', '').replace('who is', '').replace('tell me about', '').strip()
            if len(query) > 2:
                response = wikipedia.summary(query, sentences=2)
            else:
                response = "I'm not quite sure about that. Could you please rephrase or ask something else?"
        except wikipedia.exceptions.DisambiguationError as e:
            response = f"That could refer to several things. Could you be more specific? For example: {', '.join(e.options[:3])}"
        except wikipedia.exceptions.PageError:
            response = "I couldn't find information on that specifically, but I'm learning more every day! What else would you like to know?"
        except Exception:
            response = "That's a great question! I'm still expanding my knowledge base, but I can help with facts, time, or jokes for now."

    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)
