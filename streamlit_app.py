import streamlit as st

st.set_page_config(page_title="Vinted Listing Generator", page_icon="👗")

st.title("👗 Vinted Listing Generator")
st.write("Create mockup listings easily!")

# --- INPUT SECTION ---
st.header("📝 Item Details")

col1, col2 = st.columns(2)

with col1:
    title = st.text_input("Title", placeholder="e.g., Zara Black Dress")
    brand = st.text_input("Brand", placeholder="e.g., Zara, H&M, Nike")
    category = st.selectbox("Category", [
        "Dresses", "Tops", "Pants", "Shoes", 
        "Bags", "Accessories", "Jackets"
    ])

with col2:
    size = st.selectbox("Size", ["XS", "S", "M", "L", "XL", "XXL"])
    condition = st.selectbox("Condition", [
        "New with tags", "New without tags", 
        "Very good", "Good", "Satisfactory"
    ])
    price = st.number_input("Price (€)", min_value=1, max_value=1000, value=25)

description = st.text_area(
    "Description", 
    placeholder="Describe your item... Include measurements, flaws, etc."
)

# Image upload
uploaded_image = st.file_uploader("Upload Photo", type=["jpg", "png", "jpeg"])

# --- PREVIEW SECTION ---
st.header("👀 Listing Preview")

if st.button("Generate Preview", type="primary"):
    
    st.divider()
    
    # Mockup card
    preview_col1, preview_col2 = st.columns([1, 2])
    
    with preview_col1:
        if uploaded_image:
            st.image(uploaded_image, width=200)
        else:
            st.image("https://via.placeholder.com/200x250?text=No+Image", width=200)
    
    with preview_col2:
        st.subheader(title if title else "Your Item Title")
        st.write(f"**€{price}**")
        st.write(f"🏷️ {brand if brand else 'Brand'} | 📏 {size} | {condition}")
        st.write(f"📁 {category}")
        st.divider()
        st.write(description if description else "Your description will appear here...")
    
    # Copy-paste text version
    st.header("📋 Copy-Paste Text")
    
    listing_text = f"""
{title}

💰 Price: €{price}
🏷️ Brand: {brand}
📏 Size: {size}
📁 Category: {category}
✨ Condition: {condition}

📝 Description:
{description}

---
Listed with Vinted Listing Generator ✨
    """
    
    st.code(listing_text, language=None)
    
    st.success("✅ Listing generated! Copy the text above.")
