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
        with st.spinner("🎨 그림 그리는 중... (최대 1분 정도 걸릴 수 있어요)"):
            try:
                url = f"https://image.pollinations.ai/prompt/{quote(prompt)}"
                res = requests.get(
                    url,
                    params={"width": width, "height": height, "model": "flux", "nologo": "true"},
                    timeout=120,
                )
                res.raise_for_status()
                st.success("완료!")
                st.image(res.content, use_container_width=True)
                st.download_button("이미지 저장", res.content, file_name="image.jpg", mime="image/jpeg")
            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")
                st.info("15초 정도 기다렸다가 다시 눌러보세요. 연속으로 누르면 제한에 걸릴 수 있어요.")

st.markdown("---")
st.caption("💡 tip: 프롬프트는 영어로 쓰고 '스타일'이나 '색상'을 명시하면 더 잘 나와요!")