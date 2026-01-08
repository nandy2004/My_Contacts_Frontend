import streamlit as st
import requests

base_url="https://my-contacts-fmmh.vercel.app/"

st.header("My Contacts")
tabs=st.tabs(['Contacts'])
with tabs[0]:
    res=requests.get(base_url + '/contacts')
    Contacts=res.json()
    st.data_editor(Contacts)




