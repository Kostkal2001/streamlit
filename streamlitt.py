import streamlit as st

# 👉 ΒΑΛΕ εδώ το embed URL σου
PBI_URL = "https://app.powerbi.com/reportEmbed?reportId=3e1cd853-4060-45d1-af6f-15a1f4ea2de9&autoAuth=true&ctid=a94d6204-7914-4359-9965-6c9990686591"

st.set_page_config(page_title="Dashboard", layout="wide")

# Κρύψε το UI του Streamlit
st.markdown("""
<style>
  #MainMenu, header, footer {visibility: hidden;}
  .block-container {padding-top: 0rem; padding-bottom: 0rem;}
</style>
""", unsafe_allow_html=True)

# ✨ 3 στήλες: κενό - περιεχόμενο - κενό (κεντραρισμένο 100%)
left, center, right = st.columns([1, 8, 1])

with center:
    # Το πλάτος θα είναι το 100% της μεσαίας στήλης (άρα κεντραρισμένο),
    # κι εσύ απλά ρύθμισε το ύψος (vh) – το height της συνάρτησης πρέπει να είναι >= pixel ύψους
    html = f"""
    <div style="display:flex;justify-content:center;">
      <iframe src="{PBI_URL}" style="width:100%; max-width:1400px; height:85vh; border:0;" allowfullscreen="true"></iframe>
    </div>
    """
    st.components.v1.html(html, height=int(0.85*1080))

