positive_words = ["good", "great", "nice", "amazing", "love"]
negative_words = ["bad", "terrible", "hate", "awful", "worse"]

def analyze_sentiment(text):
    text_l = text.lower()
    score = 0
    for w in positive_words:
        if w in text_l:
            score += 1
    for w in negative_words:
        if w in text_l:
            score -= 1

    if score > 0:
        return "Positive"
    if score < 0:
        return "Negative"
    return "Neutral"

if __name__ == "__main__":
    samples = [
        "I love this!",
        "This is awful...",
        "It is okay, nothing special.",
        "The product is great but the service is terrible."
    ]

    for s in samples:
        print(s, "->", analyze_sentiment(s))
