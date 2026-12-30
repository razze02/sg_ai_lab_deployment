import streamlit as st
def home():
    st.title("Hello World")
    st.header("1.Text")
    st.subheader("This is subheader")
    st.write("Halo halo haloooo")
    st.markdown("Aku **tebal** and **italic**")

    st.header("3.Input")
    name=st.text_input("Nama Anda")
    color=st.selectbox("Warna Favorit", ["Merah", "Biru", "Hijau"])
    agree=st.checkbox("agree")
    if st.button("Submit"):
        st.success(f"HI {name}, you chose{color}")
        st.write("Agree", agree)

    st.header("4.Layout")
    left,right=st.columns(2)
    left.write("Left Columns")
    rate=st.slider("seberapa ganteng gw", min_value=0, max_value=100, value=100)
    right.write("Right Columns")


def slidePage():
    st.header("2.Slider")
    age = st.slider("age: ", min_value=0, max_value=150, value=20)
    st.write("Umur anda", age)

homepage = st.Page(home, title="Home", icon="1️⃣", default=True)
sliderpage = st.Page(slidePage, title="Slider", icon="1️⃣")
page = st.navigation([homepage,sliderpage], position="hidden")

st.sidebar.title("My AI gw")
st.sidebar.write("Punya gw")

page.run()