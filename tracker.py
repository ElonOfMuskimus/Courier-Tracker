import streamlit as st
import folium
from streamlit_folium import st_folium

# --- CONFIGURATION ---
st.set_page_config(page_title="Delivery Tracker", layout="wide")

# --- LEVEL 5 CONCEPT: STATE MANAGEMENT ---
# Unlike the QR code gen, we need the app to "remember" where the driver is 
# even when we click buttons. This simulates a Database.
if 'driver_lat' not in st.session_state:
    st.session_state.driver_lat = 40.748817  # Start at Empire State Building
if 'driver_lon' not in st.session_state:
    st.session_state.driver_lon = -73.985428
if 'status' not in st.session_state:
    st.session_state.status = "Preparing Order"

# --- SIDEBAR: THE DRIVER APP ---
# This simulates what the driver sees on their phone
with st.sidebar:
    st.header("🏍️ Driver Controls")
    st.write(f"**Current Status:** {st.session_state.status}")
    
    # Status Updates
    if st.button("🍳 Start Cooking"):
        st.session_state.status = "Cooking"
    if st.button("📦 Pick Up Order"):
        st.session_state.status = "Out for Delivery"
    if st.button("✅ Mark Delivered"):
        st.session_state.status = "Delivered"

    st.divider()
    
    st.write(" **Simulate GPS Movement**")
    col1, col2, col3 = st.columns(3)
    # These buttons simulate the GPS pinging a new location
    with col2:
        if st.button("⬆️"):
            st.session_state.driver_lat += 0.001
    
    col4, col5, col6 = st.columns(3)
    with col4:
        if st.button("⬅️"):
            st.session_state.driver_lon -= 0.001
    with col6:
        if st.button("➡️"):
            st.session_state.driver_lon += 0.001
            
    col7, col8, col9 = st.columns(3)
    with col8:
        if st.button("⬇️"):
            st.session_state.driver_lat -= 0.001

# --- MAIN PAGE: THE MANAGER DASHBOARD ---
# This visualizes the data stored in our "State"
st.title("🍕 Pizza Tracker 3000")

# 1. Status Indicator
if st.session_state.status == "Delivered":
    st.success("Order has been delivered! 🎉")
elif st.session_state.status == "Out for Delivery":
    st.warning("Driver is on the way! 🏍️")
else:
    st.info("Restaurant is preparing your food. 🍳")

# 2. Map Visualization
# We center the map on the driver's current location
m = folium.Map(location=[st.session_state.driver_lat, st.session_state.driver_lon], zoom_start=15)

# Add a marker for the driver
folium.Marker(
    [st.session_state.driver_lat, st.session_state.driver_lon],
    popup="Driver Location",
    tooltip="Delivery Driver",
    icon=folium.Icon(color="red", icon="motorcycle", prefix="fa")
).add_to(m)

# Render the map
st_folium(m, width=800, height=500)