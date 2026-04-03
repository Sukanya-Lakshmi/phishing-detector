import pandas as pd

#load dataset
df = pd.read_csv("data/phishing.csv")

#show first five rows
#print(df.head())

#check data set info
#print(df.info())

#checking missing values
#print(df.isnull().sum())

#features (x) and target (y)
x = df.drop("Result", axis=1)
y = df["Result"]

#print(x.head())
#print(y.head())

#train-test split
from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

print("training data:", x_train.shape)
print("testing data:", x_test.shape)

#train the model (random farest)
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier()
model.fit(x_train, y_train)

#test accuracy
from sklearn.metrics import accuracy_score

y_pred = model.predict(x_test)

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

#mini challenge
#print("prediction for first test sample:", model.predict([x_test.iloc[0]]))

print(x.columns)