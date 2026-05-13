import streamlit as st
import datetime as dt

st.set_page_config(page_title="Parking", page_icon="🅿️")

@st.cache_resource
def get_parking_data():
    return {"zajete": False, "kto": "", "czas": ""}

data = get_parking_data()

st.title("🅿️ Parking Monitoring")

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
            # Poprawka strefy czasowej (UTC+2 dla Polski w czasie letnim)
            teraz_polska = dt.datetime.now() + dt.timedelta(hours=2)
            data["zajete"] = True
            data["kto"] = kto
            data["czas"] = teraz_polska.strftime("%H:%M")
            st.rerun()
        else:
            st.warning("Wpisz imię!")

st.divider()
if st.button("🔄 Odśwież status"):
    st.rerun()
