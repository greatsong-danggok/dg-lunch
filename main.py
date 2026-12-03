# main.py
# '두근두근 급식실' 스트림릿 앱 (메뉴 그림 추가 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍚")

# 2. 앱 제목 표시
st.title("두근두근 급식실")

# 3. 날짜와 급식 안내
st.subheader("12월 3일(목) 점심 메뉴")

# 4. 메뉴 이름과 그림 주소를 함께 저장 (딕셔너리: "이름": "주소")
# 딕셔너리는 순서대로 저장되므로 아래 순서대로 화면에 보입니다.
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 5. 하트 수 저장 공간 만들기
# st.session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 주는 저장소입니다.
# 처음 앱이 실행될 때만 모든 메뉴의 하트 수를 0으로 만들어 둡니다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}


# 6. 하트 수를 1 올려 주는 함수
# 버튼을 누르면 이 함수가 실행됩니다.
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1


# 7. 메뉴를 한 줄씩 보여 주기 (그림 + 이름 + 하트 버튼)
for menu, image_url in menu_images.items():
    # 화면을 세 칸으로 나눕니다. (왼쪽: 그림, 가운데: 메뉴 이름, 오른쪽: 하트 버튼)
    col_img, col_name, col_btn = st.columns([2, 3, 2], vertical_alignment="center")

    # 왼쪽 칸: 메뉴 그림 표시
    with col_img:
        st.image(image_url, use_container_width=True)

    # 가운데 칸: 메뉴 이름을 글자로 표시
    with col_name:
        st.write(f"### {menu}")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 현재 하트 수가 보임)
    with col_btn:
        st.button(
            f"❤️ {st.session_state['hearts'][menu]}",
            key=f"heart_{menu}",      # 버튼마다 고유한 이름표(key)가 필요합니다.
            on_click=add_heart,       # 버튼을 누르면 실행할 함수
            args=(menu,),             # 함수에 넘겨 줄 값(메뉴 이름)
        )
