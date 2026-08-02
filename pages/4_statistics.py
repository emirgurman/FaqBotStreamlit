"""
İstatistikler Sayfası — Sistemin genel istatistiklerini gösterir.
Toplam soru sayısı, oturum sayısı, dil dağılımı ve en popüler sorular.
"""

import streamlit as st
import sys
import os
import pandas as pd


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from api.client import get_bot_stats

st.title("📊 İstatistikler")
st.markdown("---")

with st.spinner("İstatistikler yükleniyor..."):
    stats = get_bot_stats()

if not stats:
    st.error("İstatistikler yüklenemedi. API bağlantısını kontrol edin.")
    st.stop()

# ── Genel Metrikler ───────────────────────────────────────────────────────
st.subheader("📈 Genel Durum")

col1, col2, col3 = st.columns(3)
col1.metric("💬 Toplam Soru", stats.get("totalQuestions", 0))
col2.metric("👥 Toplam Oturum", stats.get("totalSessions", 0))
col3.metric("📚 Toplam FAQ", stats.get("totalFaqs", 0))

col4, col5, col6 = st.columns(3)
col4.metric("📂 Kategori", stats.get("totalCategories", 0))
col5.metric("🌐 Dil", stats.get("totalLanguages", 0))

avg = (stats.get("totalQuestions", 0) / stats.get("totalSessions", 1)) if stats.get("totalSessions", 0) > 0 else 0
col6.metric("📊 Oturum Başına Ortalama", f"{avg:.1f}")

st.markdown("---")

# ── Dil Dağılımı ──────────────────────────────────────────────────────────
st.subheader("🌍 Dil Bazında Soru Dağılımı")

lang_stats = stats.get("questionsByLanguage", [])
if lang_stats:
    df_lang = pd.DataFrame(lang_stats)
    df_lang.columns = ["Dil Kodu", "Soru Sayısı"]

    col_a, col_b = st.columns([2, 1])
    with col_a:
        st.bar_chart(df_lang.set_index("Dil Kodu"))
    with col_b:
        st.dataframe(df_lang, hide_index=True, use_container_width=True)
else:
    st.info("Henüz dil bazında veri yok.")

st.markdown("---")

# ── En Popüler Sorular ────────────────────────────────────────────────────
st.subheader("🔥 En Popüler FAQ'lar")

top_questions = stats.get("topQuestions", [])
if top_questions:
    for i, q in enumerate(top_questions, 1):
        col1, col2 = st.columns([4, 1])
        with col1:
            st.markdown(f"**{i}.** {q['question']}")
        with col2:
            st.metric("Görüntülenme", q["viewCount"])
        st.markdown("---")
else:
    st.info("Henüz FAQ görüntüleme verisi yok.")