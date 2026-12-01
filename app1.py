import streamlit as st
import pickle
import pandas as pd
from sklearn.preprocessing import StandardScaler
model=pickle.load(open('log.pkl','rb'))
scale= pickle.load(open('scale.pkl','rb'))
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
