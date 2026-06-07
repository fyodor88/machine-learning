import pandas as pd 
from sklearn.model_selection import train_test_split 

df = pd.read_csv("students.csv")

# input 
X = df[["age"]]

# output 
y = df["marks"]

X_train , X_test , y_train , y_test = train_test_split(
     X,
     y,
     test_size = 0.2 ,
     random_state = 42 
)
print("X_train = ")
print(X_train)

print("X_test = ")
print(X_test)

print("y_train = ")
print(y_train)

print("y_test = ")
print(y_test)