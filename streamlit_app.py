import streamlit as st
import datetime as dt

# Konfiguracja wyglądu
st.set_page_config(page_title="Parking", page_icon="🅿️", layout="centered")

# Wspólna pamięć dla wszystkich użytkowników
@st.cache_resource
def get_parking_data():
    return {"zajete": False, "kto": "", "czas": ""}

data = get_parking_data()

st.title("🅿️ Nasz Parking")

# Wyświetlanie statusu
if data["zajete"]:
    st.error("### STATUS: ZAJĘTE 🔴")
    st.markdown(f"**Kto:** {data['kto']}")
    st.markdown(f"**Od godziny:** {data['czas']}")
    
    st.write("") # Odstęp
    if st.button('🔓 ZWOLNIJ MIEJSCE', use_container_width=True):
        data["zajete"] = False
        data["kto"] = ""
        data["czas"] = ""
        st.rerun()
else:
    st.success("### STATUS: WOLNE 🟢")
    st.write("Miejsce czeka na Ciebie!")
    
    st.write("") # Odstęp
    kto = st.text_input("Twoje imię:", placeholder="Wpisz imię...")
    
    if st.button('🚗 ZAJMIJ MIEJSCE', use_container_width=True):
        if kto:
            # Czas w Polsce (UTC+2 w maju)
            teraz = dt.datetime.now() + dt.timedelta(hours=2)
            data["zajete"] = True
            data["kto"] = kto
            data["czas"] = teraz.strftime("%H:%M")
            st.rerun()
        else:
            st.warning("Musisz podać imię, żeby zająć miejsce!")

st.divider()

# Przycisk do ręcznego sprawdzenia statusu
if st.button("🔄 Sprawdź czy wolne (Odśwież)", use_container_width=True):
    st.rerun()

st.caption("Wskazówka: Dodaj tę stronę do ekranu głównego telefonu, aby używać jej jak aplikacji.")
