import streamlit as st
import langchain_helper

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="2026 Restaurant Generator",
    page_icon="🍽️",
    layout="centered"
)

# --- HEADER SECTION ---
st.title("🍽️ AI Restaurant Idea Generator")
st.markdown("""
    Select a cuisine from the sidebar, and our AI will dream up a 
    **unique restaurant name** and a **signature menu** for you!
""")

# --- SIDEBAR ---
st.sidebar.image("https://www.gstatic.com/lamda/images/gemini_sparkle_v002.svg", width=50)
st.sidebar.title("Configuration")

# Cuisine selection dropdown
cuisine = st.sidebar.selectbox(
    "Choose a Cuisine",
    ("Indian", "Italian", "Mexican", "Arabic", "American", "Japanese", "French", "Chinese")
)

# --- MAIN LOGIC ---
if cuisine:
    # Use a spinner to show the user the AI is working
    with st.spinner(f"👨‍🍳 Our AI Chef is creating {cuisine} ideas..."):
        try:
            # Call the backend helper function
            response = langchain_helper.generate_restaurant_name_and_items(cuisine)

            # Display the Restaurant Name
            st.divider()
            st.markdown(f"### 🏨 Recommended Name:")
            st.success(f"**{response['restaurant_name']}**")

            # Display the Menu Items
            st.markdown(f"### 📜 Signature Menu:")
            
            # Split items and clean them up
            menu_items = response['menu_items'].split(",")
            
            # Create a clean bulleted list
            for item in menu_items:
                st.write(f"✨ {item.strip()}")
                
        except Exception as e:
            st.error("Something went wrong. Please check your API key or model settings.")
            st.exception(e)

# --- FOOTER ---
st.divider()
st.caption("Powered by LangChain & Gemini 2.5 Flash • 2026 Edition")