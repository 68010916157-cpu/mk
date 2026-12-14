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
            max-width: 540px;
            padding-top: 1.5rem;
            padding-bottom: 3rem;
        }
        .stButton > button {
            width: 100%;
            border-radius: 14px;
            padding: 0.75rem 1rem;
            font-weight: 700;
            font-size: 1rem;
        }
        .hero-card {
            background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
            border: 2px solid #f59e0b;
            border-radius: 22px;
            padding: 1.5rem;
            text-align: center;
            margin-bottom: 1rem;
        }
        .final-box {
            background: linear-gradient(135deg, #fef08a 0%, #fde047 45%, #facc15 100%);
            border: 3px solid #eab308;
            border-radius: 26px;
            padding: 2rem 1.35rem;
            text-align: center;
            box-shadow: 0 12px 28px rgba(234, 179, 8, 0.28);
            margin-top: 1rem;
            margin-bottom: 1.25rem;
        }
        .final-title {
            font-size: 1.55rem;
            font-weight: 900;
            color: #422006;
            line-height: 1.45;
            margin: 0.45rem 0 0.85rem 0;
        }
        .player-badge {
            display: inline-block;
            background: #422006;
            color: #fef08a;
            padding: 0.45rem 1rem;
            border-radius: 999px;
            font-size: 1rem;
            font-weight: 700;
            margin-bottom: 0.65rem;
        }
        .pi-card {
            background: #fffbeb;
            border: 2px dashed #d97706;
            border-radius: 18px;
            padding: 1rem 1.15rem;
            text-align: left;
            color: #451a03;
            margin-top: 0.75rem;
        }
        .pi-label {
            font-size: 0.85rem;
            font-weight: 700;
            color: #b45309;
            margin-bottom: 0.25rem;
        }
        .pi-answer {
            font-size: 1.15rem;
            font-weight: 800;
            color: #422006;
            word-break: break-word;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

defaults = {
    "step": 0,
    "player_name": "",
    "kankee_level": "",
    "pi_meaning": "",
    "score": 0,
    "feedback": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


def go_next(is_correct: bool, right_msg: str, wrong_msg: str):
    if is_correct:
        st.session_state.score += 1
        st.session_state.feedback = ("success", right_msg)
    else:
        st.session_state.feedback = ("error", wrong_msg)
    st.session_state.step += 1
    st.rerun()


def reset_game():
    for k, v in defaults.items():
        st.session_state[k] = v
    st.rerun()


total_steps = 8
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
            <div style="font-size: 2.5rem;">✨💛🔥</div>
            <h2 style="margin: 0.4rem 0; color: #78350f;">เกมทายใจเฟิร์ส</h2>
            <p style="margin: 0; color: #92400e;">กรอกชื่อก่อนเข้าเล่น ส่งต่อให้เพื่อนเล่นบนมือถือได้เลย</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    name_input = st.text_input(
        "ชื่อของเธอ",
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
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 1 / 8")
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
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 2 / 8")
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
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 3 / 8")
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
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 4 / 8")
    st.subheader("4. ฉันมีแฟนอยู่คณะไหน?")

    faculty_choice = st.radio(
        "เลือกคณะ:",
        ["คณะวิทย์", "คณะมนุด", "คณะบริหาร", "คณะวิศวะ"],
        index=None,
    )
    if st.button("ถัดไป", type="primary"):
        if faculty_choice is None:
            st.warning("เลือกคณะก่อนน้า")
        else:
            go_next(
                faculty_choice == "คณะมนุด",
                "ถูกต้อง! แฟนอยู่ **คณะมนุด** ❤️",
                "ผิดน้า แฟนอยู่ **คณะมนุด** 😆",
            )


# 5: เจนนิสเป็นสะใภ้ที่ไหน -> ลาว
elif st.session_state.step == 5:
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 5 / 8")
    st.subheader("5. เจนนิสเป็นสะใภ้ที่ไหน?")

    jenny_choice = st.radio(
        "เลือกคำตอบ:",
        ["ลาว", "หนองคาย", "ชัยภูมิ", "ขอนแก่น"],
        index=None,
    )
    if st.button("ถัดไป", type="primary"):
        if jenny_choice is None:
            st.warning("เลือกคำตอบก่อนน้า")
        else:
            go_next(
                jenny_choice == "ลาว",
                "ถูกต้อง! เจนนิสเป็นสะใภ้ **ลาว** 🌍",
                "ผิดน้า เจนนิสเป็นสะใภ้ **ลาว** ต่างหาก 😂",
            )


# 6: ต้าชอบกินอะไร
elif st.session_state.step == 6:
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 6 / 8")
    st.subheader("6. ต้าชอบกินอะไร?")

    ta_options = ["1. ชาเขียว", "2. ชายจีน", "3. ชายไทย", "4. พี่เพชร"]
    ta_choice = st.radio(
        "เลือกคำตอบ:",
        ta_options,
        index=None,
    )
    if st.button("ถัดไป", type="primary"):
        if ta_choice is None:
            st.warning("เลือกคำตอบก่อนน้า")
        else:
            st.session_state.score += 1
            st.session_state.feedback = (
                "success",
                f"บันทึกคำตอบของต้าแล้ว: **{ta_choice}** 😋",
            )
            st.session_state.step = 7
            st.rerun()


# 7: ฟางฟางชอบใคร
elif st.session_state.step == 7:
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 7 / 8")
    st.subheader("7. ฟางฟางชอบใคร?")

    fang_options = ["1. แฟรงค์", "2. เมก", "3. แฟรงค์", "4. เมก"]
    fang_choice = st.radio(
        "เลือกคำตอบ:",
        fang_options,
        index=None,
    )
    if st.button("ถัดไป", type="primary"):
        if fang_choice is None:
            st.warning("เลือกคำตอบก่อนน้า")
        else:
            st.session_state.score += 1
            st.session_state.feedback = (
                "success",
                f"บันทึกคำตอบของฟางฟางแล้ว: **{fang_choice}** 👀",
            )
            st.session_state.step = 8
            st.rerun()


# 8: คันกีแค่ไหน + พิมพ์ตอบ "ปิ คืออะไร"
else:
    st.caption(f"ผู้เล่น: **{st.session_state.player_name}** | ข้อ 8 / 8")
    st.subheader("8. ตอบให้ครบก่อนเข้าหน้าสุดท้าย 🔥")

    kankee_choice = st.radio(
        "เธอคันกีแค่ไหน?",
        ["ต่ำ", "กลาง", "มาก", "มากที่สุด"],
        index=None,
    )
    pi_input = st.text_input(
        "ปิ คืออะไร?",
        value=st.session_state.pi_meaning,
        placeholder="พิมพ์คำตอบของเธอลงไปเลย...",
    )

    if st.button("ดูหน้าสุดท้ายเลย! 🎊", type="primary"):
        clean_pi = pi_input.strip()
        if kankee_choice is None:
            st.warning("เลือกความคันกี (ต่ำ / กลาง / มาก / มากที่สุด) ก่อนน้า!")
        elif not clean_pi:
            st.warning("พิมพ์ตอบก่อนว่า 'ปิ คืออะไร'!")
        else:
            st.session_state.kankee_level = kankee_choice
            st.session_state.pi_meaning = clean_pi
            st.session_state.step = 9
            st.rerun()


# หน้าสุดท้าย (step == 9)
if st.session_state.step == 9:
    st.balloons()
    st.markdown(
        f"""
        <div class="final-box">
            <div style="font-size: 2.3rem;">💛🔥👑</div>
            <div class="player-badge">
                {st.session_state.player_name} • คันกีระดับ: {st.session_state.kankee_level}
            </div>
            <div class="final-title">
                ยินดีต้อนรับสู่โลกของคนคันกีจ้าา<br>
                ของ {st.session_state.player_name}
            </div>
            <p style="margin: 0.25rem 0 0.85rem 0; font-size: 1.05rem; color: #713f12;">
                คะแนนรวม: <b>{st.session_state.score} / 7</b> ข้อ
            </p>
            <div class="pi-card">
                <div class="pi-label">คำตอบของ "{st.session_state.player_name}" ที่ว่า "ปิ คืออะไร"</div>
                <div class="pi-answer">“{st.session_state.pi_meaning}”</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.info("แคปหน้าจอนี้ส่งให้เฟิร์สดูได้เลย!")
    if st.button("เล่นใหม่อีกครั้ง 🔄"):
        reset_game()