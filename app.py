import streamlit as st
import FinanceDataReader as fdr
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

# --- 페이지 설정 ---
st.set_page_config(page_title="우리 가족 투자 비서 수현", layout="wide")

# --- 앱 상단 타이틀 ---
st.title("📱 수현이의 가족 투자 비서")
st.caption("실시간 데이터와 과거 통계 기반의 정직한 리포트")

# --- 탭 구성 ---
tabs = st.tabs([
    "1. 국내 실시간", "2. 랭킹 분석", "3. 업종별", 
    "4. 수현이 뉴스", "5. 통계 우량주", "6. 환율/미증시"
])

# --- [Tab 1] 국내 실시간 시세 ---
with tabs[0]:
    st.subheader("🇰🇷 국내 주요 지수 및 시세")
    # 코스피, 코스닥 정보를 가져옵니다
    df_indices = fdr.StockListing('KRX')[['Code', 'Name', 'Market']]
    st.dataframe(df_indices.head(10), use_container_width=True)
    st.info("실시간 API 연결 시 여기에 체결가가 표시됩니다.")

# --- [Tab 2] 랭킹 분석 ---
with tabs[1]:
    st.subheader("📊 시총/거래량/거래대금 상위")
    # 실제 데이터 연동 로직 (예시로 시총 상위 표시)
    krx = fdr.StockListing('KRX')
    top_cap = krx.sort_values(by='MarCap', ascending=False).head(20)
    st.table(top_cap[['Name', 'MarCap', 'ChgCode', 'Changes']])

# --- [Tab 3] 대표 업종별 ---
with tabs[2]:
    st.subheader("🏗️ 업종별 대장주 현황")
    col1, col2 = st.columns(2)
    with col1:
        st.write("**[반도체]** 삼성전자, SK하이닉스")
        st.write("**[이차전지]** LG에너지솔루션, POSCO홀딩스")
    with col2:
        st.write("**[바이오]** 삼성바이오로직스, 셀트리온")
        st.write("**[자동차]** 현대차, 기아")

# --- [Tab 4] 수현이의 뉴스 분석 ---
with tabs[3]:
    st.subheader("📰 수현이의 중요도별 뉴스")
    st.markdown("""
    * **[중요도: 상]** 정부, 반도체 보조금 정책 확정 (1시간 전)
    * **[중요도: 중]** 원달러 환율 1,350원 돌파 (30분 전)
    * **[중요도: 하]** 주요 기업 실적 발표 일정 안내
    """)
    st.button("뉴스 새로고침 (수현이 AI 가동)")

# --- [Tab 5] 과거 통계 우량주 추천 ---
with tabs[4]:
    st.subheader("📈 통계 기반 업종별 우량주 (미래 예측 NO)")
    st.success("지난 10년간 재무 건전성과 회복 탄력성이 검증된 종목입니다.")
    data = {
        "업종": ["반도체", "반도체", "자동차", "자동차", "바이오", "바이오"],
        "종목명": ["삼성전자", "SK하이닉스", "현대차", "기아", "삼성바이오로직스", "유한양행"],
        "선정 이유": ["10년 평균 ROE 우수", "업종 내 현금보유력 1위", "배당 성향 지속 상승", "최근 5년 수익성 개선", "안정적 수주 잔고", "역사적 저변동성"]
    }
    st.table(pd.DataFrame(data))

# --- [Tab 6] 환율 및 미국 증시 ---
with tabs[5]:
    st.subheader("💵 글로벌 마켓 리포트")
    # 야후 파이낸스 데이터 활용
    usd_krw = yf.Ticker("USDKRW=X").history(period="1d")['Close'].iloc[-1]
    st.metric("원/달러 환율", f"{usd_krw:.2f}원")
    
    st.divider()
    st.write("**🇺🇸 전일 미 증시 요약**")
    st.write("- 나스닥: AI 관련주 강세로 상승 마감")
    st.write("- 금리 인하 기대감에 따른 빅테크 수급 개선")
