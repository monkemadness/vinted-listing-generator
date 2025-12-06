import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io

st.set_page_config(page_title="Vinted Listing Generator", page_icon="👗")

st.title("👗 Vinted Listing Mockup Generator")
st.write("Generate a realistic Vinted listing image!")

# --- INPUTS ---
col1, col2 = st.columns(2)

with col1:
    title = st.text_input("Title", value="Black Mini Dress")
    brand = st.text_input("Brand", value="Zara")
    size = st.selectbox("Size", ["XS", "S", "M", "L", "XL"])
    
with col2:
    price = st.number_input("Price (€)", min_value=1, max_value=500, value=25)
    condition = st.selectbox("Condition", ["New with tags", "New", "Very good", "Good"])
    views = st.number_input("Views", min_value=0, value=124)

likes = st.number_input("Likes (hearts)", min_value=0, value=8)
uploaded_image = st.file_uploader("Upload Product Photo", type=["jpg", "png", "jpeg"])

def create_listing_image(product_img, title, price, brand, size, condition, views, likes):
    """Creates a Vinted-style listing mockup"""
    
    # Card dimensions
    card_width = 400
    card_height = 580
    
    # Create white card
    card = Image.new('RGB', (card_width, card_height), '#FFFFFF')
    draw = ImageDraw.Draw(card)
    
    # Try to load fonts (fallback to default)
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
        font_medium = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        font_price = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
    except:
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
        font_small = ImageFont.load_default()
        font_price = ImageFont.load_default()
    
    # === PRODUCT IMAGE ===
    img_area_height = 350
    if product_img:
        product_img = product_img.convert('RGB')
        product_img = product_img.resize((card_width, img_area_height), Image.Resampling.LANCZOS)
        card.paste(product_img, (0, 0))
    else:
        draw.rectangle([0, 0, card_width, img_area_height], fill='#F5F5F5')
        draw.text((card_width//2 - 50, img_area_height//2), "No Image", fill='#CCCCCC', font=font_medium)
    
    # === HEART ICON (top right) ===
    heart_x, heart_y = card_width - 45, 15
    draw.text((heart_x, heart_y), "♡", fill='#FFFFFF', font=font_large)
    
    # === PRICE TAG ===
    y_offset = img_area_height + 15
    draw.text((15, y_offset), f"€{price:.2f}", fill='#09B1BA', font=font_price)
    
    # === BRAND & SIZE ===
    y_offset += 40
    brand_size_text = f"{brand}  •  {size}"
    draw.text((15, y_offset), brand_size_text, fill='#333333', font=font_medium)
    
    # === TITLE ===
    y_offset += 28
    # Truncate title if too long
    display_title = title[:35] + "..." if len(title) > 35 else title
    draw.text((15, y_offset), display_title, fill='#666666', font=font_small)
    
    # === CONDITION ===
    y_offset += 25
    draw.text((15, y_offset), condition, fill='#888888', font=font_small)
    
    # === BOTTOM BAR (views & likes) ===
    y_offset = card_height - 40
    draw.line([(15, y_offset - 10), (card_width - 15, y_offset - 10)], fill='#EEEEEE', width=1)
    
    # Views
    draw.text((15, y_offset), f"👁 {views}", fill='#888888', font=font_small)
    
    # Likes
    draw.text((100, y_offset), f"♥ {likes}", fill='#888888', font=font_small)
    
    # === BORDER ===
    draw.rectangle([0, 0, card_width-1, card_height-1], outline='#E0E0E0', width=1)
    
    return card


# === GENERATE BUTTON ===
if st.button("🎨 Generate Listing Image", type="primary"):
    
    # Load uploaded image
    product_img = None
    if uploaded_image:
        product_img = Image.open(uploaded_image)
    
    # Create the mockup
    listing_image = create_listing_image(
        product_img, title, price, brand, size, condition, views, likes
    )
    
    st.success("✅ Listing mockup generated!")
    
    # Display the image
    st.image(listing_image, caption="Your Vinted Listing Mockup", use_container_width=False)
    
    # Download button
    buf = io.BytesIO()
    listing_image.save(buf, format='PNG')
    buf.seek(0)
    
    st.download_button(
        label="📥 Download Image",
        data=buf,
        file_name="vinted_listing.png",
        mime="image/png"
    )
