import pickle
from utils import extract_features

#load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

#take user input
url = input("Enter URL: ")

#convert url -> features
features = extract_features(url)

prediction = model.predict([features])

if prediction[0] == -1:
    print("⚠️ Phishing Website")
elif any(word in url for word in ["login", "bank", "secure"]):
    print("⚠️ Warning: URL contains suspicious keywords")
else:
    print("✅ Legitimate Website")