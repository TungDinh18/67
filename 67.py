from textblob import TextBlob

def analyze_text(text):
    blob = TextBlob(text)
    sentiment = blob.sentiment
    print(f"Text: {text}")
    print(f"Polarity: {sentiment.polarity:.2f}, Subjectivity: {sentiment.subjectivity:.2f}")

# Example
analyze_text(input("Enter text to analyze:"))
