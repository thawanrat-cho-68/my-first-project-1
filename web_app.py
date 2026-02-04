import streamlit as st
import random

# ตั้งค่าหัวข้อเว็บ
st.title("🎮 เกมทายตัวเลขเวอร์ชันเว็บ")

# สร้างตัวแปรเก็บเลขสุ่มไว้ใน Session (เพื่อให้เลขไม่เปลี่ยนเวลาหน้าเว็บรีเฟรช)
if 'secret' not in st.session_state:
    st.session_state.secret = random.randint(1, 100)

st.write("ลองทายตัวเลขระหว่าง 1 ถึง 100 ดูสิ!")

# ช่องกรอกตัวเลข
guess = st.number_input("ใส่ตัวเลขของคุณ", min_value=1, max_value=100, step=1)

if st.button("ทายผล"):
    if guess < st.session_state.secret:
        st.warning("น้อยไปหน่อย! ลองใหม่นะ")
    elif guess > st.session_state.secret:
        st.warning("มากไปนิด! ลองใหม่นะ")
    else:
        st.success(f"ยินดีด้วย! คำตอบคือ {st.session_state.secret}")
        if st.button("เริ่มเกมใหม่"):
            del st.session_state.secret
            st.rerun()
            