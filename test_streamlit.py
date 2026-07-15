import streamlit as st

# 页面标题
st.title("Streamlit简易交互演示")
# 文本输入框
username = st.text_input("请输入你的姓名：")
# 下拉选择框
grade = st.selectbox("选择你的年级", ["大一", "大二", "大三", "大四"])
# 按钮
btn = st.button("点击打招呼")

# 按钮点击逻辑
if btn:
    if username.strip() == "":
        st.warning("警告：请输入姓名后再点击按钮！")
    else:
        st.success(f"你好 {username}，你是{grade}的同学！")