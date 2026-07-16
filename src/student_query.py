import streamlit as st
from data_load import load_student_data, search_student

def student_page():
    st.header("学生信息查询")
    data = load_student_data()
    st.dataframe(data)

    name = st.text_input("输入学生姓名搜索")
    if name:
        res = search_student(data, name)
        st.subheader("查询结果")
        st.dataframe(res)