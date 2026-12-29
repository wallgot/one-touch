"""Streamlit/FastAPI 개발환경 확인용 UI; 제품 기능을 구현하지 않는다."""
import streamlit as st
from api_client import check_backend

st.set_page_config(page_title="원터치 개발환경 확인", layout="centered")
st.title("원터치팀 개발환경 확인")
st.caption("제품 화면이 아닙니다. Streamlit과 FastAPI 사이의 HTTP 연결만 확인합니다.")
if st.button("백엔드 연결 확인", type="primary"):
    ok, message = check_backend()
    if ok:
        st.success(message)
    else:
        st.error(message)
