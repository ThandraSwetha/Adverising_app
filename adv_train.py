import pandas as pd  # data frame 
import numpy as np # for numeric operations 
from sklearn.linear_model import LinearRegression
 # ml model
from sklearn.model_selection import train_test_split 
import joblib # to save the model 
import mlflow 
import mlflow.sklearn 

df = pd.read_csv('Advertisment_data.csv') 

x = df.drop(columns=['Sales'])
y = df['Sales']


x_train , x_test , y_train , y_test = train_test_split(x,y,test_size=0.2 , random_state=42)

print(df.shape)
print(x_train.shape)
print(y_train.shape)
print(x_test.shape)
print(y_test.shape)
# model fit  
model = LinearRegression()
model.fit(x_train,y_train)

joblib.dump(model, 'sal.pkl')

accuracy = model.score(x_test,y_test)

print("Accuracy : ", accuracy*100)

