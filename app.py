from flask import Flask, request, jsonify, render_template
from googletrans import Translator
import speech_recognition as sr

app = Flask(__name__)
translator = Translator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate_text():
    data = request.json
    text = data.get('text')
    from_lang = data.get('from_lang')
    to_lang = data.get('to_lang')

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    try:
        result = translator.translate(text, src=from_lang, dest=to_lang)
        return jsonify({'translated_text': result.text})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/speech-to-text', methods=['POST'])
def speech_to_text():
    recognizer = sr.Recognizer()
    from_lang = request.form.get('from_lang')

    try:
        with sr.Microphone() as source:
            print("Say something...")
            audio = recognizer.listen(source, timeout=5)
        
        text = recognizer.recognize_google(audio, language=from_lang)
        return jsonify({'text': text})
    except sr.UnknownValueError:
        return jsonify({'error': 'Could not understand audio'}), 400
    except sr.RequestError as e:
        return jsonify({'error': f'Could not request results: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)