import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

st.title("Weather Forecast Dashboard")

if "name" not in st.session_state:
    st.session_state.name = ""

if not st.session_state.name:
    name = st.text_input(
        label="Your Name",
        placeholder="Enter your name",
        label_visibility="collapsed"
    )
    if name:
        st.session_state.name = name
        st.rerun()
else:
    # Greeting logic
    now = datetime.now()
    hour = now.hour

    if 5 <= hour < 12:
        greeting = "Good Morning"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon"
    else:
        greeting = "Good Evening"

    # Greeting comes first
    st.subheader(f"{greeting}, {st.session_state.name}")

    # Then your selections
    choice = st.multiselect(
        "What are you looking for:",
        ["Temperature Trends", "Rainfall Distribution", "Humidity"]
    )

    # Show results depending on how many are selected
    if len(choice) == 3:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.write(f"Showing: {choice[0]}")
            if(choice[0]=="Rainfall Distribution"):
                st.image("rainfall_trend.png")
            elif(choice[0]=="Temperature Trends"):
                st.image("temperature_trend.png")
            else:
                st.image("humidity_trend.png")
        with col2:
            st.write(f"Showing: {choice[1]}")
            if(choice[1]=="Rainfall Distribution"):
                st.image("rainfall_trend.png")
            elif(choice[1]=="Temperature Trends"):
                st.image("temperature_trend.png")
            else:
                st.image("humidity_trend.png")
        with col3:
            st.write(f"Showing: {choice[2]}")
            if(choice[2]=="Rainfall Distribution"):
                st.image("rainfall_trend.png")
            elif(choice[2]=="Temperature Trends"):
                st.image("temperature_trend.png")
            else:
                st.image("humidity_trend.png")
    elif len(choice) == 2:
        col1,col2=st.columns(2)
        with col1:
            st.write(f"Showing: {choice[0]}")
            if(choice[0]=="Rainfall Distribution"):
                st.image("rainfall_trend.png")
            elif(choice[0]=="Temperature Trends"):
                st.image("temperature_trend.png")
            else:
                st.image("humidity_trend.png")
        with col2:
            st.write(f"Showing: {choice[1]}")
            if(choice[1]=="Rainfall Distribution"):
                st.image("rainfall_trend.png")
            elif(choice[1]=="Temperature Trends"):
                st.image("temperature_trend.png")
            else:
                st.image("humidity_trend.png")
    elif len(choice) == 1:
        col1, = st.columns(1)  
        with col1:
            st.write(f"Showing: {choice[0]}")
            if(choice[0]=="Rainfall Distribution"):
                st.image("rainfall_trend.png")
            elif(choice[0]=="Temperature Trends"):
                st.image("temperature_trend.png")
            else:
                st.image("humidity_trend.png")