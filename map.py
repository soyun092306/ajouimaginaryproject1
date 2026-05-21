import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from datetime import datetime
import os
import urllib.parse

st.set_page_config(
    page_title="매산동 길찾기 & 불편신고 지도앱",
    page_icon="🗺️",
    layout="wide"
)

st.title("수원시 매산동 길찾기 & 불편신고 지도앱")

CENTER_LAT = 37.2597
CENTER_LON = 126.9932

REPORT_FILE = "reports.csv"

if not os.path.exists(REPORT_FILE):
    reports_df = pd.DataFrame(
        columns=["접수시간", "신고유형", "신고내용", "위도", "경도", "처리상태"]
    )
    reports_df.to_csv(REPORT_FILE, index=False, encoding="utf-8-sig")

tab1, tab2, tab3 = st.tabs(["매산동 지도", "길찾기", "불편신고"])

with tab1:
    st.subheader("매산동 지도")

    m = folium.Map(
        location=[CENTER_LAT, CENTER_LON],
        zoom_start=16
    )

    folium.Marker(
        [CENTER_LAT, CENTER_LON],
        popup="수원시 매산동 / 수원역 인근",
        tooltip="매산동 중심"
    ).add_to(m)

    st_folium(m, width=1000, height=550)

with tab2:
    st.subheader("길찾기")

    st.write("출발지와 목적지를 입력하면 지도 길찾기 페이지로 연결됩니다.")

    start = st.text_input("출발지", placeholder="예: 수원역")
    end = st.text_input("목적지", placeholder="예: 매산동 행정복지센터")

    if st.button("길찾기 열기"):
        if not start or not end:
            st.warning("출발지와 목적지를 모두 입력해주세요.")
        else:
            query = urllib.parse.quote(f"{start}에서 {end}까지 길찾기")
            url = f"https://map.naver.com/p/search/{query}"

            st.success("아래 링크를 눌러 길찾기를 확인하세요.")
            st.markdown(f"[네이버 지도에서 길찾기 열기]({url})")

with tab3:
    st.subheader("불편신고")

    st.write("지도에서 불편한 위치를 클릭한 뒤 신고 내용을 작성하세요.")

    report_map = folium.Map(
        location=[CENTER_LAT, CENTER_LON],
        zoom_start=16
    )

    clicked_data = st_folium(report_map, width=1000, height=500)

    clicked_lat = None
    clicked_lon = None

    if clicked_data and clicked_data.get("last_clicked"):
        clicked_lat = clicked_data["last_clicked"]["lat"]
        clicked_lon = clicked_data["last_clicked"]["lng"]

        st.info(f"선택한 위치: 위도 {clicked_lat:.6f}, 경도 {clicked_lon:.6f}")

    category = st.selectbox(
        "신고 유형",
        ["보도블럭 파손", "불법주정차", "쓰레기 방치", "가로등 고장", "도로 파손", "기타"]
    )

    content = st.text_area(
        "신고 내용",
        placeholder="예: 수원역 근처 보도블럭이 깨져 있어 보행이 불편합니다."
    )

    if st.button("신고 접수"):
        if clicked_lat is None or clicked_lon is None:
            st.warning("먼저 지도에서 신고 위치를 클릭해주세요.")
        elif not content.strip():
            st.warning("신고 내용을 입력해주세요.")
        else:
            new_report = pd.DataFrame([{
                "접수시간": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "신고유형": category,
                "신고내용": content,
                "위도": clicked_lat,
                "경도": clicked_lon,
                "처리상태": "접수"
            }])

            old_reports = pd.read_csv(REPORT_FILE)
            reports = pd.concat([old_reports, new_report], ignore_index=True)
            reports.to_csv(REPORT_FILE, index=False, encoding="utf-8-sig")

            st.success("불편신고가 접수되었습니다.")

st.divider()

st.subheader("접수된 불편신고 목록")

reports = pd.read_csv(REPORT_FILE)
st.dataframe(reports, use_container_width=True)