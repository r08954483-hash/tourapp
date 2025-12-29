import streamlit as st
import pandas as pd

st.set_page_config(page_title="IV Planner", page_icon="🎓")

st.title("🎓 Industrial Visit Planner")
st.markdown("Customize your IV plan based on your Department and Year.")

# Input Form
with st.form("iv_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Student Name")
        dept = st.selectbox("Department", ["CSE", "ECE", "MECH", "CIVIL", "EEE"])
    with col2:
        year = st.selectbox("Year / Class", ["I Year", "II Year", "III Year", "IV Year"])
        
    submitted = st.form_submit_button("Generate Plan")

if submitted:
    st.success(f"Generated IV Plan for {name} ({dept} - {year})")
    
    # Mock Logic for Plans
    plans = {
        "CSE": {"dest": "Bangalore - Tech Park", "days": 3, "cost": 4500},
        "ECE": {"dest": "Mysore - ISRO", "days": 2, "cost": 3000},
        "MECH": {"dest": "Chennai - Auto Factory", "days": 4, "cost": 5000},
        "CIVIL": {"dest": "Hyderabad - L&T Construction", "days": 3, "cost": 4200},
        "EEE": {"dest": "Coimbatore - Wind Farm", "days": 2, "cost": 2800}
    }
    
    # Adjust mock logic slightly based on year just for variety
    base_plan = plans.get(dept, {"dest": "Local Visit", "days": 1, "cost": 1000})
    
    # Visual Itinerary
    st.subheader(f"📍 Destination: {base_plan['dest']}")
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("Duration", f"{base_plan['days']} Days")
    with col_b:
        st.metric("Estimated Cost", f"₹ {base_plan['cost']}")
        
    st.divider()
    
    st.subheader("🗓️ Itinerary Schedule")
    # Mock Itinerary Data
    itinerary_data = [
        {"Day": 1, "Activity": "Departure & Check-in", "Time": "06:00 AM"},
        {"Day": 1, "Activity": "Industry Visit Session 1", "Time": "10:00 AM"},
        {"Day": 2, "Activity": "Practical Workshop", "Time": "09:00 AM"},
        {"Day": 2, "Activity": "Sightseeing & Dinner", "Time": "06:00 PM"},
    ]
    if base_plan['days'] > 2:
        itinerary_data.append({"Day": 3, "Activity": "Return Journey", "Time": "10:00 AM"})
        
    df = pd.DataFrame(itinerary_data)
    st.table(df)
    
    st.button("Download Itinerary PDF (Mock)")
