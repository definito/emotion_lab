"""Flask server for the Emotion Detection web application."""
from flask import Flask, render_template, request

from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def index():
    """Render the main application page."""
    return render_template("index.html")

@app.route("/emotionDetector")

def detect_emotion():
    """Analyze the text from the request and return formatted emotion scores."""
    text = request.args.get("textToAnalyze", "")
    result =  emotion_detector(text)

    return ( "For the given statement, the system response is "
        f"'anger': {result['anger']},'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, 'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}."
        f"The dominant emotion is {result['dominant_emotion']}."  )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    