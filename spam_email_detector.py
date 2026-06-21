from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

emails = [
    "Win money now",
    "Claim your free prize",
    "Limited offer click here",
    "Meeting tomorrow at 10",
    "Project submission deadline",
    "Please attend the class"
]

labels = [
    "Spam",
    "Spam",
    "Spam",
    "Not Spam",
    "Not Spam",
    "Not Spam"
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(emails)

model = MultinomialNB()
model.fit(X, labels)

print("Spam Email Detector")

message = input("Enter message: ")

message_vector = vectorizer.transform([message])

prediction = model.predict(message_vector)

print("\nPrediction:", prediction[0])