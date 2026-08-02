import streamlit as st
import sys
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from api.client import get_faqs, search_faqs, get_languages, get_categories

st.title("📋 FAQ Listesi")
st.markdown("---")

# Filtreler
languages = get_languages()
language_options = {"Tümü": None}
language_options.update({lang["name"]: lang["code"] for lang in languages})

categories = get_categories()
category_options = {"Tümü": None}
category_options.update({cat["name"]: cat["id"] for cat in categories})

col1, col2 = st.columns(2)
with col1:
    selected_lang = st.selectbox("Dil", list(language_options.keys()))
with col2:
    selected_cat = st.selectbox("Kategori", list(category_options.keys()))

search_query = st.text_input("🔎 Ara", placeholder="Anahtar kelime yazın...")

# Veri çek
if search_query:
    faqs = search_faqs(search_query, language_options[selected_lang])
else:
    faqs = get_faqs(language_options[selected_lang], category_options[selected_cat])

st.markdown(f"**{len(faqs)} sonuç bulundu.**")
st.markdown("---")

if not faqs:
    st.info("Sonuç bulunamadı.")
else:
    for faq in faqs:
        with st.expander(f"❓ {faq['question']}"):
            st.markdown(f"**Cevap:** {faq['answer']}")
            st.caption(f"Kategori: {faq['categoryName']} | Dil: {faq['languageCode'].upper()}")