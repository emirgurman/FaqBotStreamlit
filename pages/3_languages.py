"""
Diller Sayfası — Sistemde tanımlı desteklenen dilleri listeler.
Kategori istatistikleri de bu sayfada gösterilir.
"""

import streamlit as st
import sys
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from api.client import get_languages, get_categories, get_faqs

st.title("🌐 Desteklenen Diller ve İstatistikler")
st.markdown("---")

# ── Diller ────────────────────────────────────────────────────────────────
st.subheader("🗣️ Diller")

languages = get_languages()

if not languages:
    st.warning("Dil listesi yüklenemedi. API bağlantısını kontrol edin.")
else:
    # Dilleri yan yana kartlar halinde göster
    cols = st.columns(len(languages))
    flag_map = {"tr": "🇹🇷", "en": "🇬🇧", "de": "🇩🇪", "fr": "🇫🇷", "es": "🇪🇸"}

    for i, lang in enumerate(languages):
        with cols[i]:
            flag = flag_map.get(lang["code"], "🌐")
            st.metric(
                label=f"{flag} {lang['name']}",
                value=lang["code"].upper(),
                delta="Aktif" if lang["isActive"] else "Pasif"
            )

st.markdown("---")

# ── Kategoriler ───────────────────────────────────────────────────────────
st.subheader("📂 Kategoriler")

categories = get_categories()

if not categories:
    st.warning("Kategori listesi yüklenemedi.")
else:
    for cat in categories:
        # Her kategorideki FAQ sayısını hesapla
        cat_faqs = get_faqs(category_id=cat["id"])
        faq_count = len(cat_faqs)

        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"**{cat['name']}**")
            if cat.get("description"):
                st.caption(cat["description"])
        with col2:
            st.metric("FAQ Sayısı", faq_count)

        st.markdown("---")