"""
FaqBot Ana Sayfa — Streamlit çok sayfalı uygulama giriş noktası.
Sol menüden Chat, FAQ Listesi ve Dil Seçimi sayfalarına geçiş yapılır.
"""

import streamlit as st


# Sayfa yapılandırması — tarayıcı sekmesi başlığı ve ikonu
st.set_page_config(
    page_title="Sık Sorulan Sorular Bot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Ana sayfa içeriği
st.title("🤖 Çok Dilli Sık Sorulan Sorular Bot")
st.markdown("---")

st.markdown("""
### Hoş Geldiniz!

Bu uygulama çok dilli bir FAQ (Sık Sorulan Sorular) bot sistemidir.

**Sol menüden bir sayfa seçin:**

| Sayfa | Açıklama |
|-------|----------|
| 💬 **Chat** | Bot ile sohbet edin, sorularınızı sorun |
| 📋 **Sık Sorulan Sorular Listesi** | Tüm sık sorulan soruları listeleyin ve arayın |
| 🌐 **Diller** | Desteklenen dilleri görüntüleyin |

---

**Desteklenen Diller:** Türkçe 🇹🇷 · English 🇬🇧 · Deutsch 🇩🇪

**Teknoloji Stack:**
- Backend: ASP.NET Core 8 Web API (C#)
- Veritabanı: MS SQL Server
- AI: Claude API (Anthropic)
- Frontend: Streamlit (Python)
- Mobil: Android (Kotlin)
""")