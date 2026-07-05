import streamlit as st

st.title("벌크업 상식 퀴즈")
st.caption("학번: 2022203009 | 이름: 남궁진혁") 

# 캐싱 기능 적용
@st.cache_data
def load_quiz_data():
    return [
        {
            "question": "벌크업을 위해 가장 권장되는 세트당 반복 횟수는?", 
            "options": ["4-7회", "8-12회", "15-20회", "21회 이상"], 
            "answer": "8-12회",
            "hint": "너무 부족해도 안좋고 너무 과해도 안좋습니다.",
            "explanation": "4-7회는 스트렝스 증가에 가깝고, 15회 이상은 근지구력 훈련에 적합합니다. 벌크업을 위해서는 8-12회가 가장 이상적입니다."
        },
        {
            "question": "벌크업을 위해 가장 중요한 식단 원칙은?",
            "options": ["무조건 단백질만 많이 먹기", "하루 섭취 칼로리를 유지 칼로리보다 높게 먹기", "탄수화물을 최대한 줄이기", "하루에 정확히 3끼만 먹기"],
            "answer": "하루 섭취 칼로리를 유지 칼로리보다 높게 먹기",
            "hint": "몸무게를 늘리려면 소비하는 양보다 더 먹어야 합니다.",
            "explanation": "벌크업의 기본은 칼로리 흑자입니다. 단백질도 중요하지만, 전체 섭취 칼로리가 부족하면 체중과 근육량을 늘리기 어렵습니다."
        },
        {
            "question": "벌크업을 위한 적정 하루 수면 시간은?", 
            "options": ["6시간", "7시간", "8시간", "10시간 이상"], 
            "answer": "8시간",
            "hint": "너무 적게 자는건 가장 좋지 않고 너무 많이 자는 것도 안좋습니다.",
            "explanation": "수면이 부족하면 근육 회복, 성장호르몬 분비, 운동 수행 능력에 부정적인 영향을 줄 수 있습니다. 벌크업을 위해서는 하루 7-9시간, 그중 8시간 수면이 권장됩니다."
        },
        {
            "question": "동일한 근육을 운동한 후, 다시 운동하기 전까지 권장되는 최소 휴식 시간은?", 
            "options": ["12시간", "24시간", "48시간", "72시간"], 
            "answer": "48시간",
            "hint": "하루보단 더 걸립니다.",
            "explanation": "강도 높은 훈련 후 근육 섬유가 손상되고 다시 합성되는 데에는 최소 48시간-72시간의 휴식이 필요합니다."
        },
        {
            "question": "  *킬러 문항*  다음 중 삼두 운동이 아닌 것은?", 
            "options": ["케이블 푸시 다운", "이지바 라잉 트라이셉 익스텐션", "케이블 오버헤드 트라이셉 익스텐션", "덤벨 프리쳐 컬"], 
            "answer": "덤벨 프리쳐 컬",
            "hint": "킬러 문항은 힌트가 없습니다!",
            "explanation": "덤벨 프리쳐 컬은 이두를 고립시켜 타격하는 대표적인 운동입니다."
        },
    ]

quiz_data = load_quiz_data()

# Streamlit 세션 상태 초기화 
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'current_idx' not in st.session_state:
    st.session_state.current_idx = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'completed' not in st.session_state:
    st.session_state.completed = False
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = []

# 로그인 기능
if not st.session_state.logged_in:
    st.subheader("로그인")
    st.write("로그인을 해주세요. (ID: admin / PW: 1234)")
    
    username = st.text_input("아이디")
    password = st.text_input("비밀번호", type="password")
    
    if st.button("로그인"):
        # 하드코딩된 계정 정보와 비교
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.success("로그인 성공! 퀴즈를 시작합니다.")
            st.rerun() 
        else:
            st.error("아이디 또는 비밀번호가 틀렸습니다.")

# 퀴즈 풀이 및 결과 확인
else:
    if not st.session_state.completed:
        q = quiz_data[st.session_state.current_idx]
        
        progress = st.session_state.current_idx / len(quiz_data)
        st.progress(progress)
        
        st.subheader(f"📝 문제 {st.session_state.current_idx + 1} / {len(quiz_data)}")
        st.write(q["question"])
        
        with st.expander("힌트 보기"):
            st.info(q["hint"])
        
        user_answer = st.radio("정답을 선택하세요:", q["options"], index=None)
        
        if st.button("제출 및 다음 문제"):
            if user_answer == None:
                st.warning("정답을 선택해주세요!")
            else:
                # 사용자가 고른 답 저장 및 점수 확인
                st.session_state.user_answers.append(user_answer)
                if user_answer == q["answer"]:
                    st.session_state.score += 1
                
                # 다음 문제로 넘어가거나 퀴즈 종료 상태로 변경
                if st.session_state.current_idx < len(quiz_data) - 1:
                    st.session_state.current_idx += 1
                    st.rerun()
                else:
                    st.session_state.completed = True
                    st.rerun()
    
    # 퀴즈를 다푼 경우 결과 화면
    else:
        st.progress(1.0)
        st.subheader("퀴즈 완료!")
        st.write(f"총 {len(quiz_data)}문제 중 **{st.session_state.score}문제**를 맞췄습니다!")
        
        if st.session_state.score == len(quiz_data):
            st.balloons()
            st.success("만점입니다!")
        else:
            st.info("틀린 문제는 밑에 해설이 있습니다")

            
        st.divider()
        st.subheader("결과 및 해설")
        
        for i, q in enumerate(quiz_data):
            user_ans = st.session_state.user_answers[i]
            correct_ans = q["answer"]
            
            if user_ans == correct_ans:
                st.success(f"**Q{i+1}. 정답입니다!** (선택한 답: {user_ans})")
            else:
                st.error(f"**Q{i+1}. 틀렸습니다.** (선택한 답: {user_ans} / 정답: {correct_ans})")
            
            st.write(f"**해설:** {q['explanation']}")
   
        st.divider()
        st.subheader("벌크업을 위한 당부의 말씀")
        st.info(
            "벌크업은 단순히 무거운 것을 드는 것만으로 완성되지 않습니다.\n\n"
            "**운동 (35%) + 영양 (40%) + 휴식 (25%)**\n\n"
            "벌크업을 위해서는 이 3가지 톱니바퀴가 모두 완벽하게 맞물려 돌아가는 것이 굉장히 중요합니다. "
        )
        st.write("---")
   
        
        if st.button("다시 풀기"):
            st.session_state.current_idx = 0
            st.session_state.score = 0
            st.session_state.completed = False
            st.session_state.user_answers = [] 
            st.rerun()