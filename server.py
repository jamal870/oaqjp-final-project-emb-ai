"""Flask web server for the emotion detection project."""
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route('/')
def render_index_page():
    """Display the emotion detector interface."""
    return render_template('index.html')


@app.route('/emotionDetector')
def detect_emotion():
    """Analyze text, or display a message if the input is invalid."""
    text_to_analyze = request.args.get('textToAnalyze', '')
    result = emotion_detector(text_to_analyze)
    if result['dominant_emotion'] is None:
        return 'Invalid text! Please try again!'
    return (
        f"For the given statement, the system response is 'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, 'fear': {result['fear']}, "
        f"'joy': {result['joy']} and 'sadness': {result['sadness']}. "
        f"The dominant emotion is <strong>{result['dominant_emotion']}</strong>."
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
