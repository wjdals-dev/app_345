import streamlit as st

# 1. 페이지 설정 및 배경색 화이트 고정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")

# 2. 사진 속 디자인을 그대로 재현하는 CSS (강력 적용)
st.markdown("""
    <style>
    /* 전체 배경 흰색 */
    .stApp {
        background-color: white;
    }
    /* 타이틀 및 텍스트 정렬 */
    h1 {
        text-align: center;
        color: #333;
        font-weight: 800 !important;
    }
    .stMarkdown p {
        text-align: center;
    }
    
    /* 입력창 디자인: 사진처럼 깔끔하게 */
    div[data-baseweb="input"] {
        background-color: #f8f9fa !important;
        border-radius: 10px !important;
    }

    /* 슬라이더 주황색 고정 */
    .stSlider [data-baseweb="slider"] div {
        background-color: #FF7F27 !important;
    }

    /* 오른쪽 결과창: 입력 불가한 회색 느낌 */
    div[data-testid="stTextInput"] input:disabled {
        background-color: #f1f3f5 !important;
        color: #495057 !important;
    }

    /* 하단 버튼 디자인 */
    /* Submit 버튼 (주황색) */
    div.stButton > button:first-child {
        background-color: #FF7F27 !important;
        color: white !important;
        border: none !important;
        height: 3.5rem !important;
        width: 100% !important;
        font-size: 1.2rem !important;
        font-weight: bold !important;
        border-radius: 10px !important;
    }
    /* Clear 버튼 (연한 회색) */
    div.stButton > button:last-child {
        background-color: #E9ECEF !important;
        color: #333 !important;
        border: none !important;
        height: 3.5rem !important;
        width: 100% !important;
        border-radius: 10px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 제목 부분
st.title("모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")
st.write("---")

# 3. 레이아웃 분할 (왼쪽: 입력 / 오른쪽: 결과)
col_left, col_mid, col_right = st.columns([1, 0.1, 1])

with col_left:
    # 사진 구성: 총 금액 -> 인원 수 -> 팁 비율 순서
    total_amount = st.number_input("총 금액 (원)", value=100000, step=1000)
    num_people = st.number_input("인원 수 (명)", value=4, min_value=1)
    st.write("") # 간격
    tip_percent = st.slider("팁/서비스 비율 (%)", 0, 20, 10)

# 계산 로직
total_calc = int(total_amount * (1 + tip_percent / 100))
per_person = int(total_calc / num_people)

with col_right:
    # 사진 구성: 1인당 금액 -> 팁 포함 총 금액
    st.text_input("1인당 금액 (원)", value=f"{per_person:,}", disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=f"{total_calc:,}", disabled=True)

st.write("")
st.write("")

# 4. 하단 버튼 배치 (좌 Clear / 우 Submit)
btn_col1, btn_col2 = st.columns(2)

with btn_col1:
    # 두 번째 버튼이 Clear (위 CSS에서 last-child로 설정)
    st.button("Clear")

with btn_col2:
    # 첫 번째 버튼이 Submit (위 CSS에서 first-child로 설정)
    if st.button("Submit"):
        st.balloons()