import streamlit as st
import requests
from pathlib import Path
from src.prompts import load_school_info, get_system_prompt

# 硅基流动API配置（替换成你自己的Key）
API_URL = "https://api.siliconflow.cn/v1/chat/completions"
API_KEY = "sk-kmjusxoerubrwceftixksekemgffqhowybrlvlwkrwptugqt"
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# 预设12个推荐问题，按身份分组
PRESET_QUESTIONS = {
    "新生": [
        "报到那天先去哪？",
        "学费什么时候交？",
        "宿舍是4人间还是6人间？",
        "有人冒充辅导员要钱怎么办？"
    ],
    "在校生": [
        "怎么开在读证明？",
        "校园卡丢了怎么补？",
        "转专业怎么转？",
        "图书馆几点关门？"
    ],
    "教师": [
        "差旅怎么报销？",
        "调课怎么申请？",
        "教室设备坏了找谁？",
        "科研项目去哪申报？"
    ]
}

# 页面初始化
st.title("小航 · 郑州航院校园信息助手")
st.divider()

# 身份选择下拉框
user_role = st.selectbox("你是？", ["新生", "在校生", "教师"])

# session_state保存输入问题，点击按钮自动填充
if "question" not in st.session_state:
    st.session_state["question"] = ""
user_question = st.text_input("输入你的校园问题", value=st.session_state["question"])

# 推荐问题按钮区，4列布局
st.markdown("### 快速提问推荐")
cols = st.columns(4)
q_list = PRESET_QUESTIONS[user_role]
for idx, q in enumerate(q_list):
    with cols[idx % 4]:
        if st.button(q, key=f"q{idx}"):
            st.session_state["question"] = q
            st.rerun()

st.divider()

# 问答主逻辑+全套异常处理
if user_question.strip():
    md_files = list(Path("data").glob("*.md"))
    # 检测知识库文件缺失
    if not md_files:
        st.warning("警告：data目录缺少校园md数据文件，无法正常问答")
    else:
        system_text = get_system_prompt(user_role, load_school_info())
        request_data = {
            "model": "Qwen/Qwen2.5-7B-Instruct",
            "messages": [
                {"role": "system", "content": system_text},
                {"role": "user", "content": user_question}
            ]
        }
        try:
            with st.spinner("AI正在检索校园资料，请稍等..."):
                resp = requests.post(API_URL, headers=HEADERS, json=request_data, timeout=30)
                # API鉴权失败
                if resp.status_code == 401:
                    st.error("API Key失效，请更换有效密钥")
                elif resp.status_code != 200:
                    st.error(f"接口异常，状态码：{resp.status_code}")
                else:
                    res_json = resp.json()
                    try:
                        answer = res_json["choices"][0]["message"]["content"]
                        st.success("AI回答：")
                        st.write(answer)
                    except (KeyError, IndexError):
                        st.error("AI返回数据格式异常，请重新提问")
        except requests.exceptions.Timeout:
            st.error("请求超时，网络较慢，请稍后重试")
        except requests.exceptions.ConnectionError:
            st.error("网络连接失败，请检查网络")
        except Exception as err:
            st.error(f"程序运行异常：{err}")
else:
    st.info("请输入问题，或点击上方推荐按钮快速提问")

st.divider()
# 底部静态电话黄页（API挂掉兜底）
st.header("📞 校园电话黄页（离线兜底）")
yellow_table = """
| 部门 | 联系电话 |
| ---- | -------- |
| 保卫处24小时（校园110） | 0371-61916110 |
| 学校总值班室 | 0371-61911000 |
| 后勤管理处 | 0371-61912800 |
| 物业报修热线 | 0371-61913110 |
| 校医院急诊（24h） | 0371-61912730 |
| 招生办公室 | 0371-61916161 |
| 网信中心 | 0371-61912718 |
"""
st.markdown(yellow_table)
st.caption("所有号码以学校官方最新通知为准")