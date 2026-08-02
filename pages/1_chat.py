"""
Chat Sayfası — Kullanıcının bot ile çok dilli sohbet ettiği ekran.
Mesaj geçmişi Streamlit session_state ile oturum boyunca saklanır.
WhatsApp benzeri baloncuk arayüzü ile gösterilir.
"""

import streamlit as st
import uuid
import sys
import os
import html
from datetime import datetime


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from api.client import ask_bot, get_languages

st.set_page_config(layout="wide")

# Sayfa başlığı
st.title("💬 Bot ile Konuş")

# ── WhatsApp Tarzı Stil ───────────────────────────────────────────────────
st.markdown("""
<style>
.st-key-chat_area {
    background: #ffffff;
    border: 1px solid #e9edef;
    border-radius: 12px;
    padding: 18px 16px;
    max-height: 65vh;
    overflow-y: auto;
}
.wa-row { display: flex; margin: 6px 0; }
.wa-row.user { justify-content: flex-end; }
.wa-row.bot { justify-content: flex-start; }
.wa-bubble {
    max-width: 70%;
    padding: 8px 14px;
    font-size: 15px;
    line-height: 1.45;
    box-shadow: 0 1px 2px rgba(0,0,0,.15);
    white-space: pre-wrap;
    word-wrap: break-word;
}
.wa-bubble.user {
    background: #d9fdd3;
    color: #111;
    border-radius: 14px 14px 2px 14px;
}
.wa-bubble.bot {
    background: #f0f2f5;
    color: #111;
    border: 1px solid #e2e5e8;
    border-radius: 14px 14px 14px 2px;
}
.wa-meta { font-size: 11px; margin-top: 4px; opacity: .6; }
.wa-row.user .wa-meta { text-align: right; }
</style>
""", unsafe_allow_html=True)


def render_bubble(role, text, time_str, source_caption=None):
    escaped = html.escape(text).replace("\n", "<br>")
    meta = f"{source_caption} · {time_str}" if source_caption else time_str
    st.markdown(f"""
    <div class="wa-row {role}">
      <div class="wa-bubble {role}">
        {escaped}
        <div class="wa-meta">{meta}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)


def render_related_faqs(related_faqs):
    if not related_faqs:
        return
    with st.expander("📎 İlgili FAQ'lar"):
        for faq in related_faqs:
            st.markdown(f"**S:** {faq['question']}")
            st.markdown(f"**C:** {faq['answer']}")
            st.markdown("---")


# Oturum ID'sini session_state'te sakla — sayfa yenilenince aynı oturum devam eder
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# Mesaj geçmişini session_state'te sakla
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Kenar Çubuğu: Dil Seçimi ──────────────────────────────────────────────
with st.sidebar:
    st.subheader("⚙️ Ayarlar")

    # API'den dil listesini çek
    languages = get_languages()
    language_options = {lang["name"]: lang["code"] for lang in languages}

    if language_options:
        selected_language_name = st.selectbox(
            "Dil Seçin",
            options=list(language_options.keys()),
            index=0
        )
        selected_language_code = language_options[selected_language_name]
    else:
        st.warning("Dil listesi yüklenemedi.")
        selected_language_code = "tr"

    st.markdown("---")
    st.caption(f"Oturum ID: `{st.session_state.session_id[:8]}...`")

    # Sohbeti temizle butonu
    if st.button("🗑️ Sohbeti Temizle"):
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())
        st.rerun()

# ── Sohbet Alanı ──────────────────────────────────────────────────────────
chat_area = st.container(key="chat_area")
with chat_area:
    for msg in st.session_state.messages:
        source_caption = None
        if msg["role"] == "assistant":
            source_caption = "🤖 AI" if msg.get("used_ai") else "📚 FAQ"
        render_bubble(msg["role"], msg["content"], msg.get("time", ""), source_caption)
        if msg["role"] == "assistant":
            render_related_faqs(msg.get("related_faqs"))

# ── Mesaj Giriş Kutusu ────────────────────────────────────────────────────
if prompt := st.chat_input("Sorunuzu yazın..."):

    now = datetime.now().strftime("%H:%M")

    # Kullanıcı mesajını geçmişe ekle
    st.session_state.messages.append({"role": "user", "content": prompt, "time": now})

    # Bot yanıtını al
    with st.spinner("Yanıt hazırlanıyor..."):
        result = ask_bot(prompt, st.session_state.session_id, selected_language_code)

    if result and "error" not in result:
        response_text = result.get("response", "Yanıt alınamadı.")
        related_faqs = result.get("relatedFaqs", [])
        used_ai = result.get("usedAI", False)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response_text,
            "related_faqs": related_faqs,
            "used_ai": used_ai,
            "time": datetime.now().strftime("%H:%M"),
        })
    else:
        error_msg = result.get("error", "Bağlantı hatası.") if result else "API'ye ulaşılamadı."
        st.session_state.messages.append({
            "role": "assistant",
            "content": f"❌ Hata: {error_msg}",
            "related_faqs": None,
            "used_ai": False,
            "time": datetime.now().strftime("%H:%M"),
        })

    st.rerun()
