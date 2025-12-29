import streamlit as st

st.set_page_config(page_title="Restaurants", page_icon="🍔")

st.title("🍔 Safe & Top Rated Restaurants")

search = st.text_input("🔍 Search for restaurants or cuisines...")

# Mock Data
restaurants = [
    {"name": "Spice Garden", "cuisine": "Indian", "rating": "4.8 ⭐", "safety": "Verified ✅", "img": "https://source.unsplash.com/200x150/?restaurant,food"},
    {"name": "Ocean Blue", "cuisine": "Seafood", "rating": "4.5 ⭐", "safety": "Verified ✅", "img": "https://source.unsplash.com/200x150/?seafood,dinner"},
    {"name": "Pasta & More", "cuisine": "Italian", "rating": "4.6 ⭐", "safety": "Standard", "img": "https://source.unsplash.com/200x150/?pasta,italian"},
    {"name": "Green Leaf", "cuisine": "Vegetarian", "rating": "4.7 ⭐", "safety": "Verified ✅", "img": "https://source.unsplash.com/200x150/?salad,veg"}
]

# Filter Logic
filtered = [r for r in restaurants if search.lower() in r['name'].lower() or search.lower() in r['cuisine'].lower()]

col1, col2 = st.columns(2)

for i, rest in enumerate(filtered):
    with (col1 if i % 2 == 0 else col2):
        st.markdown(f"""
        <div style="padding:10px; border:1px solid #ddd; border-radius:10px; margin-bottom:10px;">
            <h3>{rest['name']}</h3>
            <p><b>Cuisine:</b> {rest['cuisine']}</p>
            <p>Rating: {rest['rating']} | Safety: {rest['safety']}</p>
        </div>
        """, unsafe_allow_html=True)

if not filtered:
    st.info("No restaurants found matching your search.")
