# -*- coding: utf-8 -*-
"""隐藏页：/entrance —— 仅展示一个二维码，无任何页面入口。"""
import os

import streamlit as st
from PIL import Image

st.set_page_config(page_title="Entrance", layout="centered",
                   initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
    #MainMenu, header, [data-testid="stHeader"], [data-testid="stToolbar"],
    [data-testid="stSidebar"], [data-testid="stSidebarNav"], footer {
      display: none !important;
    }
    .block-container {
      padding-top: 6vh; max-width: 100%;
      display: flex; justify-content: center;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

HERE = os.path.dirname(os.path.abspath(__file__))
QR_PATH = os.path.normpath(os.path.join(HERE, "..", "assets", "entrance_qr.jpg"))

try:
    st.image(Image.open(QR_PATH), width=360)
except Exception:
    st.error("QR image not found")
