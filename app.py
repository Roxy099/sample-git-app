import streamlit as st

st.title('campusx an edtech company')

col1=st.columns(1)[0]

with col1:
    st.header('campus x is an online plateform')

st.header('courses')
st.subheader('DSMP')
st.subheader('DAMP')
st.subheader('DEMP')
st.subheader('DSA')

st.sidebar.title("Menu")
st.sidebar.markdown("""
- Contact
- About
- Career
- Login
""")

option=st.sidebar.selectbox('select one',['teacher','student'])
btn=st.sidebar.button('select')
if btn:
    st.title('Hello'+option)

