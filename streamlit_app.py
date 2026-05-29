import streamlit as st

# 앱 제목
st.title("🔢 구구단 출력 앱")
st.write("2단부터 9단까지의 구구단을 출력합니다.")

# 가로로 깔끔하게 배치하기 위해 4개의 열(Column) 생성
cols = st.columns(4)

# 2단부터 9단까지 반복
for i in range(2, 10):
    # 2,3,4,5단은 첫 번째 줄에, 6,7,8,9단은 두 번째 줄에 배치되도록 인덱스 계산
    col_idx = (i - 2) % 4
    
    with cols[col_idx]:
        st.subheader(f"📍 {i}단")
        
        # 1부터 9까지 곱하기 (주석의 '1~9까지' 반영)
        for j in range(1, 10):
            st.text(f"{i} x {j} = {i * j}")
        
        # 단과 단 사이 여백 주기
        st.write("")