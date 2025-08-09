import streamlit as st
import requests
import plotly.express as px
import pandas as pd

st.title("KFC Customer clasiffication")
click=st.button("predict the loyal and occational customers")
if click:
    response=requests.get("http://localhost:5000/predct")
    result=response.json()
    st.write(result["counts"])
    st.text(result["lables"])
    # st.pie_chart(result["counts"],labels=result["lables"],title="customer classification")
    st.write("KFC pie chart")
    fig=px.pie(values=result["counts"],names=result["lables"],title="costomer classcification")
    st.plotly_chart(fig)
    frame=pd.DataFrame(result["loyal_customers"])
    st.table(frame)
    frame2=pd.DataFrame(result["occational_customers"])
    st.table(frame2)
  
