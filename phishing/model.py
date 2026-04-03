import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pandas as pd

#load dataset
df = pd.read_csv("data/phishing.csv")

selected_features = [
    'URLURL_Length',
    'having_At_Symbol',
    'double_slash_redirecting',
    'Prefix_Suffix',
    'having_Sub_Domain',
    'SSLfinal_State',
    'HTTPS_token',
    'Shortining_Service',
    'Links_pointing_to_page',
    'Statistical_report'
]


x = df[selected_features]
y = df["Result"]

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

#train model
model = RandomForestClassifier()
model.fit(x_train, y_train)

#save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("model saved succesfully!")