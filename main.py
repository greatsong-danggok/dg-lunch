# main.py
# 두근두근 급식실 - 메뉴마다 하트를 누를 수 있는 스트림릿 앱

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목
st.title("두근두근 급식실")

# 3. 날짜 안내
st.subheader("12월 3일(목) 점심 메뉴")

# 4. 메뉴 목록 (리스트에 문자열로 저장)
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 5. 하트 수를 저장할 공간 만들기
#    session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 줍니다.
#    처음 실행할 때만 모든 메뉴의 하트 수를 0으로 시작합니다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 6. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 증가시킵니다.
    st.session_state["hearts"][menu_name] += 1


# 7. 메뉴를 한 줄씩 보여 주기
for menu in menus:
    # 화면을 두 칸으로 나눕니다. (왼쪽: 메뉴 이름, 오른쪽: 하트 버튼)
    col1, col2 = st.columns([3, 2])

    # 왼쪽 칸: 메뉴 이름을 글자로 보여 주기
    with col1:
        st.write(menu)

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 현재 하트 수가 보임)
    with col2:
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"heart_{menu}",      # 버튼마다 서로 다른 key가 필요합니다.
            on_click=add_heart,       # 눌렀을 때 실행할 함수
            args=(menu,),             # 함수에 넘겨줄 값 (메뉴 이름)
        )
