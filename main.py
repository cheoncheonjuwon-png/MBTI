import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="🌈 MBTI Dream Career Zone",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS Styles for Rich & Vibrant UI
st.markdown("""
<style>
    /* Global Background & Font */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }

    /* Gradient Title Banner */
    .hero-banner {
        background: linear-gradient(120deg, #845EC2, #D65DB1, #FF6F91, #FF9671, #FFC75F);
        background-size: 300% 300%;
        animation: gradientAnimation 6s ease infinite;
        padding: 35px 20px;
        border-radius: 20px;
        text-align: center;
        color: white;
        box-shadow: 0 10px 25px rgba(0,0,0,0.15);
        margin-bottom: 30px;
    }
    
    @keyframes gradientAnimation {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .hero-banner h1 {
        font-size: 2.8rem !important;
        font-weight: 800 !important;
        margin-bottom: 10px !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .hero-banner p {
        font-size: 1.2rem !important;
        opacity: 0.95;
    }

    /* Personality Tag Cards */
    .trait-badge {
        display: inline-block;
        background-color: #ffffff;
        color: #845EC2;
        padding: 8px 16px;
        border-radius: 25px;
        font-weight: bold;
        font-size: 0.95rem;
        box-shadow: 0 4px 10px rgba(0,0,0,0.08);
        margin: 4px;
        border: 2px solid #D65DB1;
    }

    /* Career Card Styling */
    .career-card {
        background: white;
        padding: 24px;
        border-radius: 18px;
        border-top: 6px solid #FF6F91;
        box-shadow: 0 8px 20px rgba(0,0,0,0.06);
        margin-bottom: 20px;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .career-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 25px rgba(0,0,0,0.12);
    }

    .career-title {
        font-size: 1.4rem;
        font-weight: bold;
        color: #2C3E50;
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* Educational Tip Box */
    .edu-tip {
        background: #FFF9E6;
        border-left: 5px solid #FFC75F;
        padding: 18px;
        border-radius: 12px;
        margin-top: 25px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.04);
    }
</style>
""", unsafe_allow_html=True)

# Data Dictionary for MBTI Careers
mbti_data = {
    "INTJ": {
        "title": "용의주도한 전략가 🧠⚡",
        "description": "상상력이 풍부하며 철저한 계획을 세우는 완벽주의자 스타일!",
        "keywords": ["#전략수립", "#논리적", "#독립적", "#분석력"],
        "careers": [
            {"name": "AI 연구원 / 데이터 과학자", "icon": "🤖", "desc": "복잡한 데이터를 분석하고 인공지능 알고리즘을 개발해 미래를 예측합니다."},
            {"name": "전략 기획 전문가", "icon": "📊", "desc": "기업이나 조직의 장기적인 비전과 효율적인 실행 전략을 설계합니다."},
            {"name": "소프트웨어 아키텍트", "icon": "💻", "desc": "거대한 거대 시스템 시스템의 전체 구조를 설계하고 기술적 방향을 제시합니다."}
        ],
        "tip": "혼자 집중해서 분석하고 체계적인 시스템을 설계하는 환경에서 잠재력이 폭발해요! 🚀"
    },
    "INTP": {
        "title": "아이디어 파신기 논리술사 🔬💡",
        "description": "지적 호기심이 높고 호기심을 지닌 탐구적인 호기심파!",
        "keywords": ["#아이디어", "#호기심", "#문제해결", "#비판적사고"],
        "careers": [
            {"name": "양자물리학자 / 과학 연구원", "icon": "⚛️", "desc": "세상의 숨겨진 원리와 법칙을 탐구하고 가설을 검증합니다."},
            {"name": "화이트해커 (보안 전문가)", "icon": "🛡️", "desc": "복잡한 시스템의 취약점을 탐색하고 최첨단 보안망을 구축합니다."},
            {"name": "철학자 / 이론가", "icon": "📚", "desc": "깊이 있는 통찰을 통해 인간과 세상의 질문에 논리적 답을 찾아갑니다."}
        ],
        "tip": "기존 규칙에 매이지 않고 자유롭게 생각을 탐구할 수 있는 연구 중심의 환경이 딱이에요! 🧪"
    },
    "ENTJ": {
        "title": "대담한 통솔자 👑🦁",
        "description": "피할 수 없는 진취적인 리더이자 카리스마 넘치는 지휘관!",
        "keywords": ["#리더십", "#목표지향", "#결단력", "#조직관리"],
        "careers": [
            {"name": "CEO / 스타트업 창업가", "icon": "🚀", "desc": "비전을 제시하고 팀을 이끌어 새로운 시장과 가치를 창출합니다."},
            {"name": "경영 컨설턴트", "icon": "💼", "desc": "기업의 경영 문제를 정확히 진단하고 확실한 솔루션을 제시합니다."},
            {"name": "투자 은행가 (IB)", "icon": "📈", "desc": "대규모 자금을 운용하고 효율적인 금융 자산 전략을 기획합니다."}
        ],
        "tip": "큰 목표를 세우고 사람들을 지휘하여 거대한 성과를 만들어내는 자리가 잘 맞아요! 🔥"
    },
    "ENTP": {
        "title": "뜨거운 논쟁을 즐기는 변론가 🎭🔥",
        "description": "솔직하고 창의적인 도전을 두려워하지 않는 정열가!",
        "keywords": ["#창의력", "#변화무쌍", "#토론", "#혁신가"],
        "careers": [
            {"name": "벤처 투자가 (VC)", "icon": "💰", "desc": "혁신적인 아이디어를 선별하고 미래 잠재력에 과감히 투자합니다."},
            {"name": "크리에이티브 디렉터", "icon": "🎨", "desc": "기발하고 색다른 아이디어로 감각적인 광고와 브랜드 마케팅을 이끕니다."},
            {"name": "정치 전략가", "icon": "🎙️", "desc": "탁월한 설득력과 즉흥 대처 능력으로 정책 및 선거 캠페인을 기획합니다."}
        ],
        "tip": "반복적인 단순 루틴 업무보다는 매일 새로운 도전이 기다리는 Dynamic한 환경이 최고예요! ⚡"
    },
    "INFJ": {
        "title": "통찰력 있는 선의의 옹호자 🔮🕊️",
        "description": "조용하지만 사람들에게 깊은 영감을 주는 이상가!",
        "keywords": ["#통찰력", "#공감", "#이념가", "#가치지향"],
        "careers": [
            {"name": "심리상담사 / 치료사", "icon": "🧩", "desc": "타인의 내면을 이해하고 마음의 상처를 진심으로 치유합니다."},
            {"name": "소설가 / 시나리오 작가", "icon": "✍️", "desc": "상상력과 통찰을 바탕으로 사람들에게 감동을 주는 이야기를 짓습니다."},
            {"name": "환경 운동가 / NGO 디렉터", "icon": "🌱", "desc": "더 나은 세상과 사회적 가치를 실현하기 위해 헌신합니다."}
        ],
        "tip": "단순한 돈벌이보다는 '타인과 사회에 긍정적인 영향'을 줄 수 있는 가치 있는 직업이 적합해요! 💖"
    },
    "INFP": {
        "title": "열정적인 중재자 🎨🌟",
        "description": "신중하고 친절하며 언제나 신념을 지키는 낭만파!",
        "keywords": ["#창의성", "#감수성", "#자유로움", "#진정성"],
        "careers": [
            {"name": "웹툰 작가 / 일러스트레이터", "icon": "🖌️", "desc": "자신만의 풍부한 감성과 독창적인 세계관을 시각적 예술로 표현합니다."},
            {"name": "음악 프로듀서", "icon": "🎧", "desc": "깊은 감수성을 바탕으로 마음을 울리는 멜로디와 가사를 만듭니다."},
            {"name": "유저 경험(UX) 디자이너", "icon": "📱", "desc": "사용자의 마음과 행동 패턴에 깊이 공감하는 유용한 앱 환경을 디자인합니다."}
        ],
        "tip": "자신의 창의성과 표현의 자유가 보장되는 따뜻하고 우호적인 분위기가 중요해요! 🌈"
    },
    "ENFJ": {
        "title": "정의로운 사회운동가 🌟📣",
        "description": "넘치는 카리스마와 영향력으로 좌중을 사로잡는 지도자!",
        "keywords": ["#소통력", "#리더십", "#이타심", "#성장지원"],
        "careers": [
            {"name": "진로 교육 교사 / 교수", "icon": "👩‍🏫", "desc": "학생들의 잠재력을 발견하고 올바른 길로 이끄는 멘토 역할을 합니다."},
            {"name": "인재 개발(HRD) 전문가", "icon": "🤝", "desc": "조직 구성원들의 역량을 강화하고 협력하는 문화를 디자인합니다."},
            {"name": "아나운서 / 스피치 코치", "icon": "🎤", "desc": "명확하고 감동적인 전달력으로 대중과 유연하게 소통합니다."}
        ],
        "tip": "타인의 성장을 돕고, 협동적인 문화를 주도하며 사람들을 이끌 때 가장 행복해요! 🌻"
    },
    "ENFP": {
        "title": "재기발랄한 활동가 🎈✨",
        "description": "창의적이고 자유로운 영혼을 지닌 인기 만점 에너지파!",
        "keywords": ["#열정", "#친화력", "#아이디어", "#에너지"],
        "careers": [
            {"name": "콘텐츠 크리에이터 / 유튜버", "icon": "📹", "desc": "넘치는 기획력과 개성으로 세상 사람들과 재미있게 소통합니다."},
            {"name": "이벤트 프롬프터 / 공연 기획자", "icon": "🎪", "desc": "새롭고 흥미진진한 축제와 퍼포먼스를 기획하여 즐거움을 선물합니다."},
            {"name": "글로벌 마케터", "icon": "🌐", "desc": "트렌드를 신속하게 읽고 독창적인 캠페인으로 매력을 알립니다."}
        ],
        "tip": "틀에 박힌 관료적인 문화는 NO! 자유로운 분위기에서 열정을 발산할 수 있어야 해요! 🎉"
    },
    "ISTJ": {
        "title": "청렴결백한 논리주의자 📐🛡️",
        "description": "사실에 입각하여 신뢰할 수 있는 철두철미한 원칙주의자!",
        "keywords": ["#책임감", "#체계적", "#신뢰성", "#원칙준수"],
        "careers": [
            {"name": "공인회계사 (CPA)", "icon": "📊", "desc": "기업의 재무 데이터를 정확하고 정직하게 감사하며 관리합니다."},
            {"name": "법원 행정관 / 판사", "icon": "⚖️", "desc": "법률과 규정에 근거해 공정하고 명확한 판결과 절차를 수행합니다."},
            {"name": "품질 관리(QC) 엔지니어", "icon": "🔍", "desc": "제품의 완성도와 안정성을 까다롭고 철저하게 검증합니다."}
        ],
        "tip": "명확한 지침과 규칙이 있고, 노력한 만큼 안정적인 결과를 얻는 환경에서 빛을 발해요! 🏛️"
    },
    "ISFJ": {
        "title": "용감한 수호자 🛡️🌸",
        "description": "소중한 사람들을 지키기 위해 헌신하는 따뜻한 헌신가!",
        "keywords": ["#배려", "#세심함", "#협조적", "#성실함"],
        "careers": [
            {"name": "간호사 / 의료 전문가", "icon": "🩺", "desc": "환자의 상태를 세심하게 돌보고 정성껏 보살핍니다."},
            {"name": "초등학교 교사", "icon": "🏫", "desc": "어린이들의 성장을 따뜻한 애정과 세심한 주의로 인내심 있게 돕습니다."},
            {"name": "박물관 큐레이터", "icon": "🏛️", "desc": "소중한 역사적 유물과 문화재를 다정하고 깔끔하게 보존/관리합니다."}
        ],
        "tip": "남을 후원하고 돕는 명확한 조력자 역할이자 안정적이고 조용한 환경이 딱이에요! 🌷"
    },
    "ESTJ": {
        "title": "엄격한 관리자 👔📋",
        "description": "사물과 사람을 관리하는 데 뛰어난 능력을 지닌 조직가!",
        "keywords": ["#조직력", "#실행력", "#리더십", "#규율"],
        "careers": [
            {"name": "프로젝트 매니저 (PM)", "icon": "📅", "desc": "예산, 일정, 인력을 철저히 배분하여 프로젝트를 성공으로 이끕니다."},
            {"name": "경찰 간부 / 군 장교", "icon": "🚔", "desc": "사회 질서와 규율을 확립하고 카리스마로 조직을 통솔합니다."},
            {"name": "병원 행정 관리자", "icon": "🏥", "desc": "거대한 의료기관의 수술적 운용을 합리적이고 체계적으로 관리합니다."}
        ],
        "tip": "명확한 계급과 역할 분담이 확실하고, 효율성을 기반으로 한 추진 환경에 적합해요! ⚡"
    },
    "ESFJ": {
        "title": "사교적인 외교관 🤝🍰",
        "description": "타인에게 봉사하는 친절함과 넘치는 사교성을 겸비한 분위기 메이커!",
        "keywords": ["#친화력", "#봉사", "#분위기메이커", "#조화"],
        "careers": [
            {"name": "항공 승무원", "icon": "✈️", "desc": "승객들에게 밝은 미소와 완벽한 서비스를 통해 편안한 여행을 제공합니다."},
            {"name": "호텔 지배인 / 서비스 디렉터", "icon": "🏨", "desc": "고객의 니즈를 즉각 파악하여 최고의 만족감과 응대를 설계합니다."},
            {"name": "사회복지사", "icon": "❤️", "desc": "도움이 필요한 지역사회 이웃들에게 따뜻한 손길을 건넵니다."}
        ],
        "tip": "동료들과 끈끈한 유대감을 형성하고 사람들에게 즉각적인 고마움을 얻는 업무가 최고예요! 🥳"
    },
    "ISTP": {
        "title": "만능 재주꾼 🛠️🏎️",
        "description": "냉철한 이성과 도구를 능숙하게 다루는 대담한 실용주의자!",
        "keywords": ["#문제해결", "#실용적", "#도구활용", "#관찰력"],
        "careers": [
            {"name": "항공기 / 로봇 정비사", "icon": "🔧", "desc": "기계 시스템의 원리를 이해하고 고장 난 부분을 정확하게 수리합니다."},
            {"name": "응급구조사 (EMT)", "icon": "🚑", "desc": "위기 상황에서 순발력과 위기관리 능력으로 인명을 구합니다."},
            {"name": "카레이서 / 프로 카스턴트", "icon": "🏎️", "desc": "뛰어난 기계 제어 능력과 정교한 감각으로 한계에 도전합니다."}
        ],
        "tip": "몸이나 도구를 직접 활용해 즉각적인 문제를 현실적으로 해결할 때 큰 보람을 느껴요! ⚙️"
    },
    "ISFP": {
        "title": "호기심 많은 예술가 🎨🌿",
        "description": "새로운 것을 시도할 준비가 된 유연하고 매력 넘치는 예술가!",
        "keywords": ["#미적감각", "#유연함", "#자유로운영혼", "#조화"],
        "careers": [
            {"name": "패션 디자이너 / 스타일리스트", "icon": "👗", "desc": "트렌디한 감각과 미적 안목으로 사람들의 매력을 극대화합니다."},
            {"name": "수의사 / 테라피스트", "icon": "🐾", "desc": "말없는 동물들과 온화하게 교감하며 마음과 건강을 치료합니다."},
            {"name": "플로리스트 / 조경사", "icon": "💐", "desc": "자연의 아름다움을 다듬어 공간을 아름답게 연출합니다."}
        ],
        "tip": "경쟁이 극심한 곳보다는 자신의 미적 감각과 온화한 성품을 발휘할 조용한 환경이 어울려요! 🍃"
    },
    "ESTP": {
        "title": "모험을 즐기는 사업가 🏄‍♂️⚡",
        "description": "위험을 기꺼이 감수하는 명석한 두뇌와 압도적인 행동파!",
        "keywords": ["#행동파", "#위기관리", "#순발력", "#모험심"],
        "careers": [
            {"name": "응급의학과 의사", "icon": "👨‍⚕️", "desc": "일초를 다투는 일촉즉발의 현장에서 즉각적이고 정확한 처치를 행합니다."},
            {"name": "스포츠 스타 / 트레이너", "icon": "🏋️‍♂️", "desc": "뛰어난 신체 감각과 승부욕으로 최고의 성과를 이끌어냅니다."},
            {"name": "현장 이벤트 MC / 프로듀서", "icon": "📢", "desc": "돌발 상황에 능숙하게 대처하며 현장의 열기를 뜨겁게 끌어올립니다."}
        ],
        "tip": "앉아서 이론만 공부하는 것보다 직접 몸으로 부딪히는 다이내믹한 현장이 적성에 맞습니다! 💥"
    },
    "ESFP": {
        "title": "자유로운 영혼의 연예인 🎤✨",
        "description": "주변 사람들을 절대 지루할 틈 없게 만드는 즉흥적 에너지왕!",
        "keywords": ["#스타성", "#즐거움", "#공감능력", "#사교성"],
        "careers": [
            {"name": "뮤지컬 배우 / 연기자", "icon": "🎭", "desc": "무대 위에서 무한한 에너지와 감정을 표현하여 관객을 매료시킵니다."},
            {"name": "파티 플래너 / 이벤트 전문가", "icon": "🎉", "desc": "사람들에게 잊지 못할 즐겁고 완벽한 오락 순간을 선사합니다."},
            {"name": "여행 가이드 / 가이드 크리에이터", "icon": "🧳", "desc": "새로운 장소의 즐거움을 감칠맛 나게 전달하며 사람들을 안내합니다."}
        ],
        "tip": "사람들과 직접 스킨십하며 매일 웃음과 에너지를 주고받는 환호받는 일터가 제격이에요! 🌟"
    }
}

# ---------------- Streamlit UI Layout ----------------

# Header Banner
st.markdown("""
<div class="hero-banner">
    <h1>✨ MBTI Dream Career Zone ✨</h1>
    <p>성격 유형으로 알아보는 나만의 맞춤 꿈 탐색 여행 🚀🎨</p>
</div>
""", unsafe_allow_html=True)

# Sidebar - Selection
st.sidebar.header("🎯 내 MBTI 선택하기")
st.sidebar.write("자신의 MBTI 유형을 클릭해보세요!")

selected_mbti = st.sidebar.selectbox(
    "👉 MBTI 16가지 유형 중 선택:",
    list(mbti_data.keys()),
    index=0
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip**: 진로 교육 수업 시 학생들이 서로의 직업 추천 결과를 비교하며 토의해볼 수 있습니다!")

# Main Content Body
info = mbti_data[selected_mbti]

# MBTI Title Header
st.markdown(f"## {selected_mbti} - {info['title']}")
st.markdown(f"#### *\"{info['description']}\"*")

# Keywords
st.markdown("<div style='margin-bottom: 15px;'>", unsafe_allow_html=True)
for kw in info['keywords']:
    st.markdown(f"<span class='trait-badge'>{kw}</span>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

st.write(" ")

# Recommended Careers Section
st.subheader("🌟 추천 직업 BEST 3")

col1, col2, col3 = st.columns(3)
columns = [col1, col2, col3]

for idx, career in enumerate(info['careers']):
    with columns[idx]:
        st.markdown(f"""
        <div class="career-card">
            <div class="career-title">{career['icon']} {career['name']}</div>
            <p style="color: #666; font-size: 0.95rem; line-height: 1.5;">{career['desc']}</p>
        </div>
        """, unsafe_allow_html=True)

# Educational Tip Section
st.markdown(f"""
<div class="edu-tip">
    <h4 style="margin: 0 0 8px 0; color: #D65DB1;">🎓 [진로 교육 한마디] 어떤 환경에서 잘 성장할까요?</h4>
    <p style="margin: 0; font-size: 1.05rem; color: #444;">{info['tip']}</p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Interactive Activity Section for Students
st.subheader("📝 나만의 꿈 노트 작성하기")
user_reflection = st.text_area(
    "이 직업들 중 가장 관심이 가는 직업은 무엇인가요? 이유와 함께 적어봅시다!",
    placeholder="예: AI 연구원이 마음에 들어요. 평소에 인공지능 기술과 코딩에 관심이 많기 때문이에요! 💻"
)

if st.button("🎉 제출하고 축하 폭죽 터뜨리기!"):
    if user_reflection.strip():
        st.balloons()
        st.success("멋진 꿈이네요! 여러분의 꿈을 응원합니다! 🌈✨")
    else:
        st.warning("내용을 조금이라도 작성한 후에 제출해 주세요! ✏️")

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #888;'>Made with ❤️ for Career Education | Streamlit App</p>", unsafe_allow_html=True)
