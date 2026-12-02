# 🎨 AI 그림 생성기 (Streamlit + Pollinations, 키 불필요)
from urllib.parse import quote
import requests
import streamlit as st

st.set_page_config(page_title="AI 그림 생성기", page_icon="🖼️", layout="centered")
st.title("🖼️ AI 그림 생성기")
st.caption("프롬프트를 입력하면 이미지를 생성합니다. (무료, 키 불필요)")

prompt = st.text_area(
    "그리고 싶은 내용을 입력해보세요!",
    placeholder="예: a cyberpunk cat in space, neon colors (영어가 더 잘 나와요)",
    height=150,
)

size = st.radio("이미지 크기", ["1024x1024", "768x1024", "1024x768"], horizontal=True)
width, height = map(int, size.split("x"))

if st.button("이미지 생성하기"):
    if not prompt:
        st.warning("그리고 싶은 내용을 입력해주세요.")
    else:
        url = (
            f"https://image.pollinations.ai/prompt/{quote(prompt)}"
            f"?width={width}&height={height}&model=flux&nologo=true"
        )
        st.success("이미지가 준비됐어요! 아래 버튼을 눌러 확인하세요.")
        st.link_button("🖼️ 이미지 확인하기", url)


st.markdown("---")
st.caption("💡 tip: 프롬프트는 영어로 쓰고 '스타일'이나 '색상'을 명시하면 더 잘 나와요!")