import streamlit as st
import random
import time

st.set_page_config(page_title="AI Guide", page_icon="🤖")

st.title("🤖 AI Travel Assistant")
st.markdown("Ask me anything about your trip, safety, or IV planning!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What is the best time to visit Mysore?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # Mock AI Response Logic
        responses = [
            "That's a great question! For IV trips, I recommend planning 2 months in advance.",
            "Based on your safety preferences, I suggest sticking to verified zones.",
            "The approximate cost for a 3-day trip to Bangalore is around ₹4500 per student.",
            "Creating an itinerary... Day 1: Visit, Day 2: Workshop. Sounds good?",
            "In case of emergency, please use the SOS button in the Safety tab immediately."
        ]
        assistant_response = random.choice(responses)
        
        # Simulate typing
        for chunk in assistant_response.split():
            full_response += chunk + " "
            time.sleep(0.05)
            message_placeholder.markdown(full_response + "▌")
        message_placeholder.markdown(full_response)
        
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
