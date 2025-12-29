import streamlit as st
import time

st.set_page_config(page_title="Safety Center", page_icon="🚨")

st.title("🚨 Tourist Safety Center")
st.warning("Use the features below only in case of emergency.")

# SOS Section
st.subheader("Emergency Alarm")
st.markdown("Press the button below to trigger the safety protocol and notify emergency contacts.")

if st.button("SOS - TRIGGER ALARM", type="primary"):
    with st.spinner("Activating Emergency Protocol..."):
        time.sleep(2)
    st.error("🆘 EMERGENCY ALARM ACTIVATED!")
    st.markdown("**Actions Taken:**")
    st.markdown("- 📡 Location sent to Family")
    st.markdown("- 🚓 Local Police Notified")
    st.markdown("- 🔔 Loud Alarm Sounding (Simulated)")
    st.audio("https://interactive-examples.mdn.mozilla.net/media/cc0-audio/t-rex-roar.mp3") # Placeholder sound

st.divider()

# Safety Tips
st.subheader("🛡️ Safety Tips for Tourists")
with st.expander("Travel Safety Key Points"):
    st.markdown("""
    - **Share Live Location**: Always share your live location with a trusted family member.
    - **Emergency Numbers**: Keep local emergency numbers saved (Police: 100, Ambulance: 108).
    - **Avoid Isolated Areas**: Stick to well-lit and crowded areas at night.
    """)

with st.expander("Clg/Family Group Guidelines"):
    st.markdown("""
    - **Buddy System**: Always move in pairs or groups.
    - **Roll Call**: Regular attendance checks during the trip.
    """)
