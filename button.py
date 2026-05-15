import streamlit as st

# 웹페이지 기본 설정
st.set_page_config(
    page_title="클릭 횟수 세기",
    page_icon="🖱️",
    layout="centered"
)

# CSS로 웹페이지 디자인 꾸미기
st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }

    .title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: #222222;
        margin-top: 40px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #666666;
        margin-bottom: 40px;
    }

    .count-box {
        background-color: white;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0px 4px 15px rgba(0, 0, 0, 0.1);
        text-align: center;
        margin: 30px auto;
        max-width: 500px;
    }

    .count-number {
        font-size: 60px;
        font-weight: bold;
        color: #4f8cff;
    }

    .count-text {
        font-size: 22px;
        color: #333333;
    }

    div.stButton > button {
        display: block;
        margin: 0 auto;
        width: 250px;
        height: 60px;
        font-size: 22px;
        font-weight: bold;
        border-radius: 15px;
        border: none;
        background-color: #4f8cff;
        color: white;
    }

    div.stButton > button:hover {
        background-color: #2f6fe4;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# 클릭 횟수 저장
if "count" not in st.session_state:
    st.session_state.count = 0

# 화면 구성
st.markdown('<div class="title">버튼 클릭 횟수 세기</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">버튼을 누르면 클릭한 횟수가 올라가는 웹페이지입니다.</div>', unsafe_allow_html=True)

st.markdown(f"""
<div class="count-box">
    <div class="count-text">현재 클릭 횟수</div>
    <div class="count-number">{st.session_state.count}</div>
    <div class="count-text">번 클릭했습니다</div>
</div>
""", unsafe_allow_html=True)

# 버튼
if st.button("클릭하기"):
    st.session_state.count += 1
    st.rerun()

# 초기화 버튼
if st.button("초기화"):
    st.session_state.count = 0
    st.rerun()