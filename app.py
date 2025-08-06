from flask import Flask, render_template, request, redirect, url_for
from textblob import TextBlob

app = Flask(__name__)

@app.route('/')
def index():
    """Homepage with form to enter movie review"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle sentiment analysis and show results"""
    if request.method == 'POST':
        # Get the review text from the form
        review_text = request.form['review']
        
        if not review_text.strip():
            # If no text entered, redirect back to homepage
            return redirect(url_for('index'))
        
        # Perform sentiment analysis using TextBlob
        blob = TextBlob(review_text)
        polarity = blob.sentiment.polarity
        
        # Determine sentiment based on polarity
        if polarity > 0:
            sentiment = "Positive"
            sentiment_class = "positive"
        elif polarity < 0:
            sentiment = "Negative" 
            sentiment_class = "negative"
        else:
            sentiment = "Neutral"
            sentiment_class = "neutral"
        
        # Calculate confidence score (absolute value of polarity)
        confidence = abs(polarity) * 100
        
        return render_template('result.html', 
                             review=review_text,
                             sentiment=sentiment,
                             sentiment_class=sentiment_class,
                             confidence=round(confidence, 2),
                             polarity=round(polarity, 3))

if __name__ == '__main__':
    app.run(debug=True)