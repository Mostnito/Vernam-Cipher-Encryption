import streamlit as st
Alphabet = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]


def Encryption(plaintext: str, otp: str) -> str:
    PlainText=plaintext.upper()
    OTPT=otp.upper()
    if len(PlainText) != len(OTPT):
        print("ขนาดไม่สัมพันธ์กัน")
        return
    CipherText = []
    for Plain, OT in zip(PlainText, OTPT):
        idx = (Alphabet.index(Plain) + Alphabet.index(OT)) % 26
        CipherText.append(Alphabet[idx])
    return("".join(CipherText))

def Decryption(ciphertext: str, otp: str) -> str:
    CipherText=ciphertext.upper()
    OTPT=otp.upper()
    if len(CipherText) != len(OTPT):
        print("ขนาดไม่สัมพันธ์กัน")
        return
    PlainText = []
    for Cipher, OT in zip(CipherText,OTPT):
        idx = (Alphabet.index(Cipher) - Alphabet.index(OT)) % 26
        PlainText.append(Alphabet[idx])
    return("".join(PlainText))
st.set_page_config(page_title="Vernam Cipher (One-Time Pad)", layout="centered")
st.title("Vernam Cipher (One-Time Pad)")
mode = st.radio("กรุณาเลือกโหมดการทำงาน", ["Encryption", "Decryption"], horizontal=True)
col1, col2 = st.columns(2)
with col1:
    text = st.text_input("Plaintext" if mode == "Encryption" else "Ciphertext")
with col2:
    otpt = st.text_input("One-Time Pad Text")


if st.button("ยืนยัน", type="primary"):
    try:
        if not text or not otpt:
            st.warning("กรุณากรอกข้อมูลให้ครบ")
        elif len(text) != len(otpt):
            st.error("ขนาดข้อความต้องเท่ากัน")
        else:
            if mode == "Encryption":
                out = Encryption(text, otpt)
                st.success("เข้ารหัสสำเร็จ")
                st.code(out, language="text")
            else:
                out = Decryption(text, otpt)
                st.success("ถอดรหัสสำเร็จ")
                st.code(out, language="text")
    except ValueError as e:
        st.error("เกิดข้อผิดพลาด")
st.caption("จัดทำโดย")
st.caption("นายฐปนวัฒน์ สุนันต๊ะ 66311353")
st.caption("นายณชพงษ์ กลิ่นรอด 66311377")
st.caption("นางสาววิโรษณาธ์ แก้วกุลวงษ์ 66314804")