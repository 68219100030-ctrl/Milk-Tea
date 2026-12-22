import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="MILK TEA BOOKING",
    page_icon="🥤"
)

#กำหนดราคาตั๋ว
prices = {
    "ชานมไต้หวัน":25,
    "ชาไทย":30,
    "ชาเขียว":40
}

#แสดงหัวข้อเว็บไซต์
st.title("🥤 MILK TEA BOOKING")
st.write("ระบบสั่งจองชานมไข่มุกออนไลน์")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("เมนูเครื่องดื่ม")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ชานมไต้หวัน")
  st.write("25 บาท")

with col2:
  st.info("ชาไทย")
  st.write(" 30 บาท")

with col3:
  st.info("ชาเขียว")
  st.write("40 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
ticket = st.selectbox(
    "เลือกเมนูเครื่องดื่ม",
    ["ชานมไต้หวัน","ชาไทย","ชาเขียว"]
)
quantity = st.number_input(
    "จำนวนแก้ว",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices.get(ticket)
total = price * quantity

st.write("ราคาต่อแก้ว: ",price,"บาท")
st.write("จำนวน: ",quantity,"แก้ว")
st.subheader(f"ยอดรวม {total:,} บาท")
st.divider()

#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name.strip() == "":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อเครื่องดื่มเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("เมนูเครื่องดื่ม:",ticket)
    st.write("จำนวน:",quantity,"แก้ว")
    st.write("ราคาต่อแก้ว:",price,"บาท")

    st.success(f"ยอดชำระ {total:,} บาท")
st.caption("MILK TEA BOOKING")
