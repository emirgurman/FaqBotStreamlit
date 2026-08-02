import requests
import urllib3
import sys
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import API_BASE_URL, VERIFY_SSL

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_languages():
    try:
        r = requests.get(f"{API_BASE_URL}/api/language", verify=VERIFY_SSL, timeout=10)
        d = r.json()
        return d.get("data", []) if d.get("success") else []
    except:
        return []

def get_categories():
    try:
        r = requests.get(f"{API_BASE_URL}/api/category", verify=VERIFY_SSL, timeout=10)
        d = r.json()
        return d.get("data", []) if d.get("success") else []
    except:
        return []

def get_faqs(language_code=None, category_id=None):
    try:
        params = {}
        if language_code:
            params["languageCode"] = language_code
        if category_id:
            params["categoryId"] = category_id
        r = requests.get(f"{API_BASE_URL}/api/faq", params=params, verify=VERIFY_SSL, timeout=10)
        d = r.json()
        return d.get("data", []) if d.get("success") else []
    except:
        return []

def search_faqs(query, language_code=None):
    try:
        params = {"q": query}
        if language_code:
            params["languageCode"] = language_code
        r = requests.get(f"{API_BASE_URL}/api/faq/search", params=params, verify=VERIFY_SSL, timeout=10)
        d = r.json()
        return d.get("data", []) if d.get("success") else []
    except:
        return []

def ask_bot(message, session_id, language_code=None):
    try:
        payload = {"message": message, "sessionId": session_id, "languageCode": language_code}
        r = requests.post(f"{API_BASE_URL}/api/bot/ask", json=payload, verify=VERIFY_SSL, timeout=120)
        d = r.json()
        return d.get("data") if d.get("success") else {"error": d.get("message", "Hata")}
    except Exception as e:
        return {"error": str(e)}

def get_chat_history(session_id):
    try:
        r = requests.get(f"{API_BASE_URL}/api/bot/history/{session_id}", verify=VERIFY_SSL, timeout=10)
        d = r.json()
        return d.get("data", []) if d.get("success") else []
    except:
        return []

def get_bot_stats():
    """
    Sistem geneli istatistiklerini getirir.
    Toplam soru, oturum, FAQ ve dil dağılımı bilgilerini içerir.
    """
    try:
        r = requests.get(f"{API_BASE_URL}/api/bot/stats", verify=VERIFY_SSL, timeout=10)
        d = r.json()
        return d.get("data") if d.get("success") else None
    except:
        return None

def get_all_history(limit=100):
    """
    Sistemin son N sohbet kaydını getirir.
    Session ID'ye bakmaksızın tüm kullanıcıların sohbetlerini listeler.
    """
    try:
        r = requests.get(
            f"{API_BASE_URL}/api/bot/all-history",
            params={"limit": limit},
            verify=VERIFY_SSL,
            timeout=10
        )
        d = r.json()
        return d.get("data", []) if d.get("success") else []
    except:
        return []