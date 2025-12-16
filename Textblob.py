from textblob import TextBlob

text="Programming is tough!"
analysis=TextBlob(text)
sentiment=analysis.sentiment.polarity

if sentiment>0:
    print("Positive Attitude")
elif sentiment<0:
    print("Negative Attitude")
else:
    print("Neutral Attitude")