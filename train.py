import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pickle
from sklearn.preprocessing import StandardScaler
df= pd.read_csv('claimants.csv')
df.fillna({'CLMSEX':df.CLMSEX.mode()[0],'CLMINSUR':df.CLMINSUR.mode()[0],'SEATBELT':df.SEATBELT.mode()[0],
          'CLMAGE':df.CLMAGE.median()},inplace=True)
features= df.drop(columns=['CASENUM','ATTORNEY'])
target= df[['ATTORNEY']]
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test= train_test_split(features,target,train_size=0.85,random_state=100,stratify=target)
print(x_train.shape)
print(x_test.shape)
print(y_train.shape)
print(y_test.shape)
std_sca=StandardScaler()
x_train[['CLMAGE','LOSS']]= std_sca.fit_transform(x_train[['CLMAGE','LOSS']])
x_test[['CLMAGE','LOSS']]= std_sca.transform(x_test[['CLMAGE','LOSS']])
log_model=LogisticRegression()
log_model.fit(x_train,y_train)
y_pred= log_model.predict(x_test)
accuracy_score(y_test,y_pred)
file='log.pkl'
pickle.dump(log_model,open(file,'wb'))
scale= 'scale.pkl'
pickle.dump(std_sca,open(scale,'wb'))
