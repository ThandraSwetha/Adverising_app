# collection.insert_many(res)
import pymongo 
import pandas as pd 
import numpy as np 
import streamlit as st
import requests
# MongoDB connection
client = pymongo.MongoClient("mongodb://localhost:27017")
db = client["Advertisment_database"]
collection = db["advertisment"]
collect = db["Pridicted_sales"]

st.markdown( 
    """
    <style>

    .stApp{
            background-image : url("https://img.freepik.com/premium-photo/background_954436-54.jpg?w=740");
            background-size: cover 
            
    }

    section[data-testid="stSidebar"] > div:first-child {
    background-image: url("https://thumbs.dreamstime.com/b/pale-pink-background-texture-banner-web-one-single-color-162427171.jpg");
    background-size: cover;
}

    </style>
    
""",
unsafe_allow_html=True
)

st.markdown(
    "<h1 style='color: #ff6347; text-align: center;'>🔥 Sales Prediction 🔥</h1>",
    unsafe_allow_html=True
)



tv = st.sidebar.text_input("📺 TV ")
radio =st.sidebar.text_input("📻 Radio")
newspaper = st.sidebar.text_input("📰 Newspaper")

sub = st.button("Submit")
if(sub):
    st.write("TV :" , tv)
    st.write("Radio :", radio)
    st.write("Newspaper :", newspaper)
    try:
        data = {
         # if you give int then u should wrtite int only in fastapi input 
        "Tv": float(tv),
        "Radio": float(radio),
        "Newspaper": float(newspaper)   
          }
        res = requests.post("http://127.0.0.1:8000/predict", json = data)
        result = res.json()
        mam = result["Predicted Sales"]

    # Step 3: Show it on screen
        prd = round(mam,3)
        st.write("Predicted Sales:", prd)
        if (tv!="" and radio!="" and newspaper!=""):
            collect.insert_one( {
        "TV" : tv, 
        "Radio" : radio,
        "Newspaper" : newspaper,
        "Pridicted Sales" : prd
})
    except ValueError:
        st.error("⚠️ Please enter valid numbers.")
    except:
        st.error("🚫 Server error or connection issue.")

