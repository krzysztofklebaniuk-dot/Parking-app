import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Parking", page_icon="🅿️")

st.title("🅿️ Parking Monitoring")

# Używamy prostego mechanizmu 'cache', aby stan był wspólny dla użytkowników (uproszczenie)
if 'parking_status' not in st.session_state:
    st.session_state.parking_status = {"zajete": False, "kto": "", "czas": ""}

# Nagłówek wizualny
if st.session_state.parking_status["zajete"]:
    st.error(f"### ZAJĘTE 🔴")
    st.write(f"Zajął: **{st.session_state.parking_status['kto']}**")
    st.write(f"Godzina: {st.session_state.parking_status['czas']}")
    
    if st.button('ZWOLNIJ MIEJSCE', use_container_width=True):
        st.session_state.parking_status["zajete"] = False
        st.rerun()
else:
    st.success("### WOLNE 🟢")
    kto = st.text_input("Kto zajmuje?", placeholder="np. Tomek")
    
    if st.button('ZAJMIJ MIEJSCE', use_container_width=True):
        if kto:
            st.session_state.parking_status["zajete"] = True
            st.session_state.parking_status["kto"] = kto
            st.session_state.parking_status["czas"] = datetime.now().strftime("%H:%M")
            st.rerun()
        else:
            st.warning("Wpisz chociaż imię lub inicjał!")

st.divider()
st.caption("Aplikacja dla 5 osób. Odśwież stronę, aby zobaczyć aktualny status.")
