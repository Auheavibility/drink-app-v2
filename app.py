import json
from pathlib import Path

import streamlit as st


MENU_PATH = Path(__file__).with_name("menu.json")
GROUP_CODE = "CLASS2026"
GROUP_NAME = "班級飲料團購"


def load_menu():
    with MENU_PATH.open(encoding="utf-8") as menu_file:
        return json.load(menu_file)


def main():
    st.set_page_config(page_title="班級飲料團購", page_icon="🧋")
    st.title("🧋 班級飲料團購")

    menu = load_menu()
    if "orders" not in st.session_state:
        st.session_state.orders = []
    if "joined_group" not in st.session_state:
        st.session_state.joined_group = False

    st.subheader("進入團購")
    with st.form("join_group_form"):
        entered_code = st.text_input("請輸入團購代碼", placeholder="輸入團購代碼")
        join_clicked = st.form_submit_button("進入團購")

    if join_clicked:
        if entered_code.strip().casefold() == GROUP_CODE.casefold():
            st.session_state.joined_group = True
            st.success(f"已進入「{GROUP_NAME}」")
        else:
            st.session_state.joined_group = False
            st.error("團購代碼錯誤，請確認後再試一次。")

    if not st.session_state.joined_group:
        return

    st.subheader("填寫飲料訂單")
    with st.form("order_form"):
        student_name = st.text_input("你的姓名")
        drink_name = st.selectbox("飲料", list(menu["drinks"]))
        sweetness = st.selectbox("甜度", menu["sweetness"])
        ice = st.selectbox("冰塊", menu["ice"])
        toppings = st.multiselect("加料（可複選）", menu["toppings"])
        note = st.text_input("備註（選填）")
        quantity = st.number_input("數量", min_value=1, max_value=99, value=1, step=1)
        submitted = st.form_submit_button("送出訂單")

    if submitted:
        if not student_name.strip():
            st.error("請先填寫你的姓名。")
        else:
            order = {
                "student_name": student_name.strip(),
                "drink": drink_name,
                "sweetness": sweetness,
                "ice": ice,
                "toppings": toppings,
                "note": note.strip(),
                "quantity": int(quantity),
            }
            st.session_state.orders.append(order)
            st.success("訂單已送出！")

    if st.session_state.orders:
        st.subheader("本次團購已送出的訂單")
        for index, order in enumerate(st.session_state.orders, start=1):
            topping_text = "、".join(order["toppings"]) or "無"
            st.write(
                f"{index}. {order['student_name']}：{order['drink']}、"
                f"{order['sweetness']}、{order['ice']}、加料：{topping_text}、"
                f"數量 {order['quantity']}"
            )


if __name__ == "__main__":
    main()
