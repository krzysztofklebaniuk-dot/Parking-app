import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Parking", page_icon="🅿️")

# --- FUNKCJA WSPÓLNEJ PAMIĘCI ---
@st.cache_resource
def get_parking_data():
    # To stworzy jeden słownik dostępny dla KAŻDEGO użytkownika
    return {"zajete": False, "kto": "", "czas": ""}

data = get_parking_data()

st.title("🅿️ Parking Monitoring")

# Nagłówek wizualny
if data["zajete"]:
    st.error(f"### STATUS: ZAJĘTE 🔴")
    st.subheader(f"Zajął: {data['kto']}")
    st.write(f"Godzina: {data['czas']}")
    
    if st.button('ZWOLNIJ MIEJSCE', use_container_width=True):
        data["zajete"] = False
        data["kto"] = ""
        data["czas"] = ""
        st.rerun()
else:
    st.success("### STATUS: WOLNE 🟢")
    kto = st.text_input("Twoje imię:", placeholder="np. Tomek")
    
    if st.button('ZAJMIJ MIEJSCE', use_container_width=True):
        if kto:
            data["zajete"] = True
            data["kto"] = kto
import datetime as dt
# ... wewnątrz logiki zajmowania miejsca:
polski_czas = dt.datetime.now() + dt.timedelta(hours=2)
data["czas"] = polski_czas.strftime("%H:%M")
            st.rerun()
        else:
            st.warning("Wpisz imię przed zajęciem!")

st.divider()
if st.button("🔄 Odśwież status"):
    st.rerun()

st.caption("Kliknij 'Odśwież', aby sprawdzić czy ktoś inny nie zajął miejsca w międzyczasie.")
