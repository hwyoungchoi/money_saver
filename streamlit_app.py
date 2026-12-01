import streamlit as st


def home_page():
    st.title("Home")
    st.write("환영합니다! 이곳은 홈 페이지입니다.")


def setting_page():
    st.title("Setting")
    st.write("설정 페이지입니다.")


pages = [
    st.Page(home_page, title="Home", icon="🏠", default=True),
    st.Page(setting_page, title="Setting", icon="⚙️"),
]

navigation = st.navigation(pages)
navigation.run()