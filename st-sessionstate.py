import streamlit as st

st.title('Python Variable Vs Session Variable')

pycount=0

if st.button('Increase Python Variable Count'):
    pycount = pycount+1

st.write(f'### Python Variable: {pycount}')

st.divider()

if "stcount" not in st.session_state:
    st.session_state.stcount=0

if st.button('Increase Session Variable'):
    st.session_state.stcount +=1

st.write(f'### Session State Variable: {st.session_state.stcount}')
st.session_state.place='chennai'
st.write(st.session_state)

