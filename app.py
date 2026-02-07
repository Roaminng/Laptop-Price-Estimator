import streamlit as st
import pickle
import numpy as np

# Load files
pipe = pickle.load(open('pipe.pkl', 'rb'))
df = pickle.load(open('df.pkl', 'rb'))

st.set_page_config(page_title="Laptop Price Estimator", layout="centered")
st.title("💻 Laptop Price Estimator")

# User Input Selectors (Pulling unique values from your data)
col1, col2 = st.columns(2)

with col1:
    brand = st.selectbox('Brand', sorted(df['brand'].unique()))
    processor = st.selectbox('Processor', sorted(df['processor'].unique()))
    cpu = st.selectbox('CPU', sorted(df['CPU'].unique()))
    ram = st.selectbox('RAM (GB)', sorted(df['Ram'].unique()))

with col2:
    ram_type = st.selectbox('RAM Type', sorted(df['Ram_type'].unique()))
    rom = st.selectbox('ROM/Storage', sorted(df['ROM'].unique()))
    rom_type = st.selectbox('Storage Type', sorted(df['ROM_type'].unique()))
    gpu = st.selectbox('GPU', sorted(df['GPU'].unique()))

os_system = st.selectbox('Operating System', sorted(df['OS'].unique()))

if st.button('Predict Price'):
    # Prepare query (Must match the 9 features used in training)
    query = np.array([brand, processor, cpu, ram, ram_type, rom, rom_type, gpu, os_system])
    query = query.reshape(1, 9)
    
    # Predict and reverse the log
    prediction = int(np.exp(pipe.predict(query)[0]))
    
    st.success(f"### Predicted Price: ₹{prediction}")