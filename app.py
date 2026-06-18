import streamlit as st
import pandas as pd

# 페이지 기본 설정
st.set_page_config(page_title="문화ON 맞춤형 추천", page_icon="🏛️", layout="centered")

# ==========================================
# 1. 진짜 2,000개 데이터 불러오기 및 병합 (캐싱하여 속도 최적화)
# ==========================================
@st.cache_data
def load_real_data():
    try:
        # 1) 원본 데이터 불러오기 (지역, 혜택 정보 확보)
        df_finder = pd.read_csv('culture_day_finder_with_reviews.csv')
        df_benefits = pd.read_csv('culture_day_benefits_with_reviews.csv')

        # 2) 장소명에서 지역 키워드를 추출하는 로직 (전국 시/군/구 매핑)
        region_mapping = {
            '서울': '서울특별시', '강남': '서울특별시', '강동': '서울특별시', '강북': '서울특별시', '강서': '서울특별시', '관악': '서울특별시', '광진': '서울특별시', '구로': '서울특별시', '금천': '서울특별시', '노원': '서울특별시', '도봉': '서울특별시', '동대문': '서울특별시', '동작': '서울특별시', '마포': '서울특별시', '서대문': '서울특별시', '서초': '서울특별시', '성동': '서울특별시', '성북': '서울특별시', '송파': '서울특별시', '양천': '서울특별시', '영등포': '서울특별시', '용산': '서울특별시', '은평': '서울특별시', '종로': '서울특별시', '중랑': '서울특별시', '홍대': '서울특별시', '신촌': '서울특별시', '건대': '서울특별시', '명동': '서울특별시', '대학로': '서울특별시', '목동': '서울특별시', '왕십리': '서울특별시', '천호': '서울특별시', '미아': '서울특별시', '수유': '서울특별시', '신림': '서울특별시',
            '경기': '경기도', '수원': '경기도', '성남': '경기도', '분당': '경기도', '판교': '경기도', '용인': '경기도', '안양': '경기도', '평촌': '경기도', '안산': '경기도', '과천': '경기도', '광명': '경기도', '광주': '경기도', '군포': '경기도', '산본': '경기도', '부천': '경기도', '시흥': '경기도', '배곧': '경기도', '김포': '경기도', '안성': '경기도', '오산': '경기도', '의왕': '경기도', '이천': '경기도', '평택': '경기도', '하남': '경기도', '화성': '경기도', '동탄': '경기도', '고양': '경기도', '일산': '경기도', '구리': '경기도', '남양주': '경기도', '동두천': '경기도', '양주': '경기도', '연천': '경기도', '여주': '경기도', '의정부': '경기도', '파주': '경기도', '포천': '경기도', '가평': '경기도', '양평': '경기도',
            '인천': '인천광역시', '부평': '인천광역시', '송도': '인천광역시', '청라': '인천광역시', '계양': '인천광역시', '연수': '인천광역시', '구월': '인천광역시',
            '강원': '강원특별자치도', '춘천': '강원특별자치도', '원주': '강원특별자치도', '강릉': '강원특별자치도', '동해': '강원특별자치도', '태백': '강원특별자치도', '속초': '강원특별자치도', '삼척': '강원특별자치도', '홍천': '강원특별자치도', '횡성': '강원특별자치도', '영월': '강원특별자치도', '평창': '강원특별자치도', '정선': '강원특별자치도', '철원': '강원특별자치도', '화천': '강원특별자치도', '양구': '강원특별자치도', '인제': '강원특별자치도', '고성': '강원특별자치도', '양양': '강원특별자치도',
            '충북': '충청북도', '청주': '충청북도', '충주': '충청북도', '제천': '충청북도', '보은': '충청북도', '옥천': '충청북도', '영동': '충청북도', '증평': '충청북도', '진천': '충청북도', '괴산': '충청북도', '음성': '충청북도', '단양': '충청북도',
            '충남': '충청남도', '천안': '충청남도', '공주': '충청남도', '보령': '충청남도', '아산': '충청남도', '서산': '충청남도', '논산': '충청남도', '계룡': '충청남도', '당진': '충청남도', '금산': '충청남도', '부여': '충청남도', '서천': '충청남도', '청양': '충청남도', '홍성': '충청남도', '예산': '충청남도', '태안': '충청남도',
            '대전': '대전광역시', '유성': '대전광역시', '대덕': '대전광역시', '둔산': '대전광역시',
            '세종': '세종특별자치시',
            '전북': '전라북도', '전주': '전라북도', '군산': '전라북도', '익산': '전라북도', '정읍': '전라북도', '남원': '전라북도', '김제': '전라북도', '완주': '전라북도', '진안': '전라북도', '무주': '전라북도', '장수': '전라북도', '임실': '전라북도', '순창': '전라북도', '고창': '전라북도', '부안': '전라북도',
            '전남': '전라남도', '목포': '전라남도', '여수': '전라남도', '순천': '전라남도', '나주': '전라남도', '광양': '전라남도', '담양': '전라남도', '곡성': '전라남도', '구례': '전라남도', '고흥': '전라남도', '보성': '전라남도', '화순': '전라남도', '장흥': '전라남도', '강진': '전라남도', '해남': '전라남도', '영암': '전라남도', '무안': '전라남도', '함평': '전라남도', '영광': '전라남도', '장성': '전라남도', '완도': '전라남도', '진도': '전라남도', '신안': '전라남도',
            '광주': '광주광역시', '광산': '광주광역시', '상무': '광주광역시',
            '경북': '경상북도', '포항': '경상북도', '경주': '경상북도', '김천': '경상북도', '안동': '경상북도', '구미': '경상북도', '영주': '경상북도', '영천': '경상북도', '상주': '경상북도', '문경': '경상북도', '경산': '경상북도', '군위': '경상북도', '의성': '경상북도', '청송': '경상북도', '영양': '경상북도', '영덕': '경상북도', '청도': '경상북도', '고령': '경상북도', '성주': '경상북도', '칠곡': '경상북도', '예천': '경상북도', '봉화': '경상북도', '울진': '경상북도', '울릉': '경상북도',
            '경남': '경상남도', '창원': '경상남도', '마산': '경상남도', '진해': '경상남도', '진주': '경상남도', '통영': '경상남도', '사천': '경상남도', '김해': '경상남도', '밀양': '경상남도', '거제': '경상남도', '양산': '경상남도', '의령': '경상남도', '함안': '경상남도', '창녕': '경상남도', '고성': '경상남도', '남해': '경상남도', '하동': '경상남도', '산청': '경상남도', '함양': '경상남도', '거창': '경상남도', '합천': '경상남도',
            '대구': '대구광역시', '수성': '대구광역시', '달서': '대구광역시', '달성': '대구광역시', '동성로': '대구광역시',
            '부산': '부산광역시', '해운대': '부산광역시', '서면': '부산광역시', '센텀': '부산광역시', '동래': '부산광역시', '영도': '부산광역시', '사상': '부산광역시', '기장': '부산광역시',
            '울산': '울산광역시', '삼산': '울산광역시', '울주': '울산광역시',
            '제주': '제주특별자치도', '서귀포': '제주특별자치도'
        }

        def extract_region(place_name):
            name_str = str(place_name)
            for key, region in region_mapping.items():
                if key in name_str:
                    # '경기 광주'와 '광주광역시' 예외 처리
                    if key == '광주' and '경기' in name_str:
                        return '경기도'
                    return region
            return '전국'

        # 지역 정보 전처리
        df_finder['지역'] = df_finder['지역'].fillna('전국')
        # benefits 데이터는 장소명 기반으로 지역 추출
        df_benefits['지역'] = df_benefits['장소'].apply(extract_region) 

        # 합치기
        f_data = df_finder[['지역', '장소', '혜택']]
        b_data = df_benefits[['지역', '장소', '혜택']]
        df_orig = pd.concat([f_data, b_data], ignore_index=True)
        df_orig = df_orig.drop_duplicates(subset=['장소'])

        # 3) 군집화 결과 불러오기 (주피터에서 돌렸던 결과)
        df_cluster = pd.read_csv('culture_day_bert_clustered_final.csv')

        # 4) 두 데이터 병합 (장소명 기준)
        df_merged = pd.merge(df_cluster, df_orig, on='장소', how='left')
        df_merged['지역'] = df_merged['지역'].fillna('전국')
        df_merged['혜택'] = df_merged['혜택'].fillna('상세 혜택은 홈페이지 참조')

        # 5) 군집 번호에 따른 MBTI 타겟 자동 할당 (앞서 분석된 6개 군집 기준)
        def assign_mbti(cluster_id):
            if cluster_id in [0, 5]: return ['INTP', 'ISTP', 'ISTJ'] # 도서관/학술
            elif cluster_id == 1: return ['ENTJ', 'ENFJ', 'ESTJ', 'ESFJ'] # 상업영화/테마파크
            elif cluster_id == 2: return ['ISFJ', 'ISFP', 'INFJ'] # 전시/도서관 혼합
            elif cluster_id == 3: return ['ENTP', 'ENFP', 'ESTP', 'ESFP'] # 야외/자연/체험
            elif cluster_id == 4: return ['INTJ', 'INFJ'] # 박물관/미술관
            else: return ['ENFP']

        df_merged['mbtiTarget'] = df_merged['Cluster'].apply(assign_mbti)
        return df_merged

    except Exception as e:
        st.error(f"데이터를 불러오는데 실패했습니다. CSV 파일들이 같은 폴더에 있는지 확인해주세요!\n에러 내용: {e}")
        return pd.DataFrame()

# 실제 2,000개 데이터 로드!
all_places_df = load_real_data()

# ==========================================
# 2. 상태 초기화 및 질문 데이터
# ==========================================
if 'step' not in st.session_state:
    st.session_state.step = 0
if 'answers' not in st.session_state:
    st.session_state.answers = []

questions = [
    {
        "title": "이번 달 문화가 있는 날, 당신의 기분은?",
        "options": {"E": "북적북적! 활기찬 공연이나 야외 체험이 끌려 🎢", "I": "조용하게. 전시를 보거나 책을 읽으며 힐링할래 🎨"}
    },
    {
        "title": "문화생활에 비용을 쓸 때 내 생각은?",
        "options": {"S": "가성비 최고! 무료나 할인이 많은 곳이 좋아 💳", "N": "비용이 좀 들더라도 특별하고 퀄리티 있는 경험! ✨"}
    },
    {
        "title": "누구와 함께 가고 싶나요?",
        "options": {"F": "가족, 연인, 친구와 함께 소중한 추억을 👨‍👩‍👧‍👦", "T": "혼자서 온전히 내 페이스대로 깊이 있게 🎧"}
    },
    {
        "title": "장소를 고를 때 나는?",
        "options": {"J": "실패 없는 선택! 누구나 아는 유명한 대형 핫플 🏛️", "P": "나만 아는 곳! 발길 닿는 대로 찾는 동네 로컬 명소 🏡"}
    }
]

mbti_profiles = {
    'INTJ': '고독한 지식 탐구자', 'INTP': '호기심 많은 동네 학자',
    'ENTJ': '주도적인 문화 기획자', 'ENTP': '호기심 폭발 로컬 탐험가',
    'INFJ': '심도있는 예술 감상가', 'INFP': '감성충만 로컬 여행자',
    'ENFJ': '열정적인 핫플 가이드', 'ENFP': '자유로운 이색 체험가',
    'ISTJ': '꼼꼼한 기록 보관자', 'ISFJ': '다정다감 문화안내원',
    'ESTJ': '계획적인 핫플 방문러', 'ESFJ': '트렌디한 문화 리더',
    'ISTP': '조용한 북카페 마니아', 'ISFP': '사색하는 동네 갤러리스트',
    'ESTP': '즉흥적인 동네 활동가', 'ESFP': '에너지 넘치는 로컬 인싸'
}

# ==========================================
# 3. 화면 렌더링
# ==========================================
st.title("🏛️ 문화ON")
st.subheader("나만의 문화가 있는 날 유형 찾기 테스트")
st.markdown("---")

if all_places_df.empty:
    st.warning("데이터가 준비되지 않았습니다. CSV 파일을 확인해주세요.")
else:
    # [Step 0] 초기 정보 입력
    if st.session_state.step == 0:
        st.info(f"✨ 분석된 **{len(all_places_df):,}개**의 전국 문화시설 데이터가 준비되어 있습니다!")

        # 불필요한 연령대/성별 입력을 제거하고 심플하게 '지역'만 선택하도록 수정
        region = st.selectbox("가고 싶은 지역이 어디야?", ["서울특별시", "경기도", "인천광역시", "강원특별자치도", "충청북도", "충청남도", "대전광역시", "세종특별자치시", "전라북도", "전라남도", "광주광역시", "경상북도", "경상남도", "대구광역시", "부산광역시", "울산광역시", "제주특별자치도"])

        if st.button("맞춤형 추천 시작하기", use_container_width=True):
            st.session_state.user_info = {"region": region}
            st.session_state.step = 1
            st.rerun()

    # [Step 1~4] 심리테스트 질문
    elif 1 <= st.session_state.step <= 4:
        current_q = st.session_state.step - 1
        st.write(f"**Q{st.session_state.step} / 4**")
        st.progress(st.session_state.step / 4)

        st.markdown(f"### {questions[current_q]['title']}")

        for val, text in questions[current_q]['options'].items():
            if st.button(text, use_container_width=True):
                st.session_state.answers.append(val)
                st.session_state.step += 1
                st.rerun()

    # [Step 5] 결과 화면 (진짜 데이터 필터링)
    elif st.session_state.step == 5:
        mbti = "".join(st.session_state.answers)
        profile_name = mbti_profiles.get(mbti, '문화 탐험가')
        user_info = st.session_state.user_info

        st.success(f"🎉 {len(all_places_df):,}개의 장소 중 {user_info['region']}에 가고 싶은 당신을 위한 최적의 결과를 찾았습니다!")
        st.markdown(f"<h1 style='text-align: center; color: #1E3A8A; font-size: 3rem;'>{mbti}</h1>", unsafe_allow_html=True)
        st.markdown(f"<h3 style='text-align: center; color: #4B5563;'>{profile_name}</h3>", unsafe_allow_html=True)
        st.markdown("---")

        st.markdown("#### 🎁 이번 주 문화의 날 추천 스팟")

        # === 🚀 데이터베이스 실시간 필터링 로직 ===
        # 1. MBTI 조건에 맞는 장소 필터링
        mask_mbti = all_places_df['mbtiTarget'].apply(lambda x: mbti in x)
        targeted_df = all_places_df[mask_mbti]

        # 2. 선택한 지역 기반으로 필터링
        local_df = targeted_df[targeted_df['지역'] == user_info['region']]
        national_df = targeted_df[targeted_df['지역'] == '전국']

        # 3. 해당 지역의 장소 우선, 모자라면 전국 단위(에버랜드, 영화관 등) 추가
        final_places = local_df.to_dict('records')
        if len(final_places) < 3:
            final_places.extend(national_df.to_dict('records'))

        # 4. 최대 3~4곳만 무작위 추출 또는 상위 추출
        final_places = final_places[:4]

        if len(final_places) == 0:
            st.warning("앗! 현재 선택하신 조건과 지역에 꼭 맞는 데이터가 부족합니다. 다른 유형으로 다시 시도해보세요.")
        else:
            for place in final_places:
                cluster_num = place['Cluster']
                st.info(f"📍 **[{place['지역']}] {place['장소']}** (매칭 군집: {cluster_num})\n\n👉 **혜택:** {place['혜택']}")

        st.markdown("---")
        if st.button("↻ 다시 테스트하기", use_container_width=True):
            st.session_state.step = 0
            st.session_state.answers = []
            st.rerun()
