import streamlit as st
from student_query import student_page
from chat import chat_page

st.set_page_config(page_title="学生管理系统", layout="wide")
st.title("学生数据与AI分流平台")

menu = st.sidebar.selectbox(
    label="功能菜单",
    options=["学生信息查询", "AI对话", "电话黄页"]
)

if menu == "学生信息查询":
    student_page()
elif menu == "AI对话":
    # 新增推荐问题按钮
    st.subheader("快速推荐提问")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("查询学生成绩"):
            st.session_state.input_text = "帮我查询学生成绩"
    with col2:
        if st.button("统计班级人数"):git commit -m "拆分首页和校园服务页面"
            st.session_state.input_text = "统计各班总人数"
    with col3:
        if st.button("查看全部学生"):
            st.session_state.input_text = "展示所有学生信息"
    chat_page()
# 新增电话黄页页面
elif menu == "电话黄页":
    st.title("校内联系电话黄页")
    st.divider()
    st.write("教务处：0371-12345678")
    st.write("学生管理处：0371-12345679")
    st.write("后勤服务中心：0371-12345680")
    st.write("校园医务室：0371-12345681")
