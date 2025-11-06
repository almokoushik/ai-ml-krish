import streamlit as st 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
import time 


st.title("This is my first streamlit application")
st.write("Welcome to my application")
st.markdown("_This is a markdown text_")

data = {
    'A': np.random.randn(100),
    'B': np.random.randn(100),
    'C': np.random.randn(100)
}

my_dataframe=pd.DataFrame(data)

st.json({"foo": "bar", "fu": "ba"})
st.metric("My metric", 42, 2)
st.dataframe(my_dataframe)

with st.echo():
    st.write("Code will be executed and printed")
    

# with st.spinner(text="In progress"):
#     time.sleep(3)
#     st.success("Done")
    
name= st.text_input("Enter your name", key="name")
st.write(f"Hello {name}!")

file= st.file_uploader("Upload a CSV")

if file is not None:
    df= pd.read_csv(file)
    st.dataframe(df)
    
    st.write("Generating plots...")
    
    fig, ax= plt.subplots()
    sns.histplot(df.iloc[:,0], ax=ax)
    st.pyplot(fig)
    
    fig2, ax2= plt.subplots()
    sns.scatterplot(x=df.iloc[:,0], y=df.iloc[:,1], ax=ax2)
    st.pyplot(fig2)


