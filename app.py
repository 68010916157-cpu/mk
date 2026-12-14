import streamlit as st

st.set_page_config(
    page_title="เกมทายใจเฟิร์ส 💛",
    page_icon="💛",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .main .block-container {
            max-width: 520px;
            padding-top: 1.5rem;
            padding-bottom: 3rem;
        }
        .stButton > button {
            width: 100%;
            border-radius: 14px;
            padding: 0.75rem 1rem;
            font-weight: 600;
            font-size: 1rem;
        }
        .hero-card {
            background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
            border: 2px solid #f59e0b;
            border-radius: 20px;
            padding: 1.5rem;
            text-align: center;
            margin-bottom: 1rem;
        }
        .final-box {
            background: linear-gradient(135deg, #fef08a 0%, #fde047 50%, #facc15 100%);
            border: 3px solid #eab308;
            border-radius: 24px;
            padding: 2rem 1.25rem;
            text-align: center;
            box-shadow: 0 10px 25px rgba(234, 179, 8, 0.25);
            margin-top: 1rem;
            margin-bottom: 1.5rem;
        }
        .final-title {
            font-size: 1.65rem;
            font-weight: 800;
            color: #422006;
            line-height: 1.45;
            margin: 0.5rem 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

if "step" not in st.session_state:
    st.session_state.step = 0
if "player_name" not in st.session_state:
    st.session_state.player_name = ""
if "score" not in st.session_state:
    st.session_state.score = 0
if "feedback" not in st.session_state:
    st.session_state.feedback = None


def go_next(is_correct: bool, right_msg: str, wrong_msg: str):
    if is_correct:
        st.session_state.score += 1
        st.session_state.feedback = ("success", right_msg)
    else:
        st.session_state.feedback = ("error", wrong_msg)
    st.session_state.step += 1
    st.rerun()


def reset_game():
    st.session_state.step = 0
    st.session_state.player_name = ""
    st.session_state.score = 0
    st.session_state.feedback = None
    st.rerun()


total_steps = 5
st.progress(min(st.session_state.step / total_steps, 1.0))

if st.session_state.feedback and st.session_state.step > 0:
    fb_type, fb_text = st.session_state.feedback
    if fb_type == "success":
        st.success(fb_text)
    else:
        st.error(fb_text)
    st.session_state.feedback = None


# 0: กรอกชื่อ
if st.session_state.step == 0:
    st.markdown(
        """
        <div class="hero-card">
            <div style="font-size: 2.5rem;">✨💛✨</div>
            <h2 style="margin: 0.4rem 0; color: #78350f;">เกมทายใจเฟิร์ส</h2>
            <p style="margin: 0; color: #92400e;">กรอกชื่อก่อนเล่น ส่งลิงก์ให้เพื่อนเล่นบนมือถือได้เลย</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    name_input = st.text_input(
        "กรอกชื่อของเธอ",
        value=st.session_state.player_name,
        placeholder="พิมพ์ชื่อที่นี่...",
    )
    if st.button("เริ่มเล่นเลย", type="primary"):
        clean_name = name_input.strip()
        if not clean_name:
            st.warning("กรอกชื่อก่อนน้า")
        else:
            st.session_state.player_name = clean_name
            st.session_state.step = 1
            st.rerun()


# 1: ทายชื่อ -> เฟิร์ส
elif st.session_state.step == 1:
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 1 / 4")
    st.subheader("1. ฉันชื่ออะไร?")

    choice = st.radio(
        "เลือกคำตอบ:",
        ["เฟิร์ส", "ฟิวส์", "แฟรงค์", "โฟกัส"],
        index=None,
    )
    if st.button("ถัดไป", type="primary"):
        if choice is None:
            st.warning("เลือกคำตอบก่อนน้า")
        else:
            go_next(
                choice == "เฟิร์ส",
                "ถูกต้อง! ฉันชื่อ **เฟิร์ส** 🎉",
                "ผิดน้า คำตอบคือ **เฟิร์ส** 😂",
            )


# 2: เลือกสีวันเกิด -> สีเหลือง
elif st.session_state.step == 2:
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 2 / 4")
    st.subheader("2. เลือกสีวันเกิดฉัน")

    color_choice = st.radio(
        "ฉันเกิดสีอะไร?",
        ["สีแดง", "สีเขียว", "สีเหลือง", "สีฟ้า"],
        index=None,
    )
    if st.button("ถัดไป", type="primary"):
        if color_choice is None:
            st.warning("เลือกสีก่อนน้า")
        else:
            go_next(
                color_choice == "สีเหลือง",
                "ถูกต้อง! ฉันเกิด **สีเหลือง** 💛",
                "ผิดน้า ฉันเกิด **สีเหลือง** 💛",
            )


# 3: ทายชื่อเพื่อน -> ฟางฟาง, ต้า
elif st.session_state.step == 3:
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 3 / 4")
    st.subheader("3. มีเพื่อนชื่ออะไรบ้าง?")
    st.write("เลือกได้หลายข้อ:")

    c_fang = st.checkbox("ฟางฟาง")
    c_ta = st.checkbox("ต้า")
    c_mint = st.checkbox("มิ้นท์")
    c_pleng = st.checkbox("เพลง")

    if st.button("ถัดไป", type="primary"):
        selected = set()
        if c_fang:
            selected.add("ฟางฟาง")
        if c_ta:
            selected.add("ต้า")
        if c_mint:
            selected.add("มิ้นท์")
        if c_pleng:
            selected.add("เพลง")

        if not selected:
            st.warning("เลือกอย่างน้อย 1 ชื่อก่อนน้า")
        else:
            go_next(
                selected == {"ฟางฟาง", "ต้า"},
                "ถูกต้อง! มี **ฟางฟาง** และ **ต้า** ✨",
                "ผิดน้า เพื่อนคือ **ฟางฟาง** และ **ต้า** 😉",
            )


# 4: แฟนอยู่คณะไหน -> คณะมนุด
elif st.session_state.step == 4:
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 4 / 4")
    st.subheader("4. ฉันมีแฟนอยู่คณะไหน?")

    faculty_choice = st.radio(
        "เลือกคณะ:",
        ["คณะวิทย์", "คณะมนุด", "คณะบริหาร", "คณะวิศวะ"],
        index=None,
    )
    if st.button("ดูหน้าสุดท้าย", type="primary"):
        if faculty_choice is None:
            st.warning("เลือกคณะก่อนน้า")
        else:
            go_next(
                faculty_choice == "คณะมนุด",
                "ถูกต้อง! แฟนอยู่ **คณะมนุด** ❤️",
                "ผิดน้า แฟนอยู่ **คณะมนุด** 😆",
            )


# หน้าสุดท้าย
else:
    st.balloons()
    st.markdown(
        f"""
        <div class="final-box">
            <div style="font-size: 2.2rem;">💛🔥💛</div>
            <div class="final-title">ยินดีต้อนรับสู้โลกของคนคันกีจ้าาาา</div>
            <p style="margin-top: 0.75rem; font-size: 1.05rem; color: #713f12;">
                <b>{st.session_state.player_name}</b> ได้ <b>{st.session_state.score} / 4</b> คะแนน
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("เล่นอีกครั้ง"):
        reset_game()