import streamlit as st
import pickle
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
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
st.title('Insurance Claim Prediction')
def user_input_parameters():
    CLMSEX= st.sidebar.radio('Select your Gender',('Male','Female'))
    CLMINSUR= st.sidebar.selectbox('Enter details of Insurance, Yes-1,No-0',[0,1])
    SEATBELT= st.sidebar.selectbox('Enter details of Seatbelt, Yes-1, No-0',[0,1])
    CLMAGE= st.sidebar.slider('Select your age',0,100)
    LOSS= st.sidebar.number_input('Enter the loss')
    dict1= {'CLMSEX':CLMSEX,'CLMINSUR':CLMINSUR,'SEATBELT':SEATBELT,'CLMAGE':CLMAGE,'LOSS':LOSS}
    features= pd.DataFrame(dict1,index=[0])
    features['CLMSEX'] = features['CLMSEX'].map({'Male': 1, 'Female': 0})
    features[['CLMAGE','LOSS']]= scale.transform(features[['CLMAGE','LOSS']])
    return features
df= user_input_parameters()
pred= model.predict(df)
pred_prob= model.predict_proba(df)
button= st.button('predict')
if button is True:
    st.subheader('Prediction')
    st.write('Eligible' if pred_prob[0][1]>=0.5 else 'Not Eligible')
    st.subheader('Probabilities')
    st.write(pred_prob)
