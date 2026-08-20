import streamlit as st
import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout='wide')
st.title('All India Rainfall',text_alignment='center')  # default=left
st.divider()

ss=st.session_state

dfrain = pd.read_csv('p1indiarainfe.csv')
dfrain=dfrain.drop(columns="Unnamed: 0")

st.sidebar.header("Menu")
ss.theme=st.sidebar.radio("Theme",['Dark','Light'])   #radio --> is a button where one button can select
st.sidebar.divider()

if ss.theme=="Dark":
    plt.style.use('dark_background')
else:
    plt.style.use('default')

miny=int(dfrain.year.min())
maxy=int(dfrain.year.max())

ss.year_range=st.sidebar.slider('Select year Range',miny,maxy,(miny,maxy))
ss.filtered=dfrain[(dfrain.year>=ss.year_range[0]) & (dfrain.year<=ss.year_range[1])]