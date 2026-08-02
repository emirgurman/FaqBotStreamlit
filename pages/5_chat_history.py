"""
Sohbet Geçmişi Sayfası — Sistemdeki tüm sohbet kayıtlarını gösterir.
Botla yapılan konuşmalar kronolojik sırayla listelenir.
"""

import streamlit as st
import sys
import os
import pandas as pd


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from api.client import get_all_history

st.title("📜 Sohbet Geçmişi")
st.markdown("---")

# ── Filtre / Ayarlar ──────────────────────────────────────────────────────
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    limit = st.slider("Gösterilecek kayıt sayısı", 10, 500, 100, 10)
with col2:
    view_mode = st.selectbox("Görünüm", ["Sohbet Kartları", "Tablo"])
with col3:
    st.write("")
    st.write("")
    refresh = st.button("🔄 Yenile")

# ── Veriyi Çek ────────────────────────────────────────────────────────────
with st.spinner("Sohbet geçmişi yükleniyor..."):
    history = get_all_history(limit)

if not history:
    st.info("📭 Henüz sohbet kaydı yok. İlk soruyu Chat sayfasından sorabilirsin.")
    st.stop()

st.markdown(f"**Toplam {len(history)} sohbet kaydı bulundu.**")
st.markdown("---")

# ── Görüntüleme ───────────────────────────────────────────────────────────
if view_mode == "Tablo":
    df = pd.DataFrame(history)
    df = df[["createdAt", "detectedLanguage", "userMessage", "botResponse", "sessionId"]]
    df.columns = ["Tarih", "Dil", "Kullanıcı Sorusu", "Bot Yanıtı", "Oturum ID"]
    df["Oturum ID"] = df["Oturum ID"].apply(lambda x: x[:8] + "...")
    st.dataframe(df, hide_index=True, use_container_width=True)
else:
    for msg in history:
        with st.expander(f"❓ {msg['userMessage'][:80]}... — {msg['createdAt'][:16]}"):
            col_a, col_b = st.columns([3, 1])

            with col_a:
                st.markdown("**Kullanıcı:**")
                st.info(msg["userMessage"])

                st.markdown("**Bot:**")
                st.success(msg["botResponse"])

            with col_b:
                st.caption(f"🌐 Dil: `{msg['detectedLanguage']}`")
                st.caption(f"📅 Tarih: `{msg['createdAt'][:16]}`")
                st.caption(f"🔑 Oturum: `{msg['sessionId'][:8]}...`")