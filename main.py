import re

text = "This is a good day but sometimes bad things happen"

positive_words = ["good"]
negative_words = ["bad"]

score = 0

for word in positive_words:
    score += len(re.findall(word, text))

for word in negative_words:
    score -= len(re.findall(word, text))

print("Sentiment Score:", score)