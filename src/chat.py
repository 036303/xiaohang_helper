import streamlit as st
import requests

def chat_page():
    st.header("AI对话（身份分流）")
    role = st.radio(label="选择身份", options=["学生", "老师"])
    user_input = st.text_area("输入问题")
    api_key = st.text_input(label="API密钥", type="password")

    if role == "学生":
        prompt = f"温柔讲解：{user_input}"
    else:
        prompt = f"专业教师详细解答：{user_input}"

    if st.button("发送提问") and api_key:
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        body = {
            "model": "gpt-3.5-turbo",
            "messages": [{"role": "user", "content": prompt}]
        }
        try:
            res = requests.post(
                url="https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=body,
                timeout=10
            )
            # 捕获401/404/500等HTTP错误
            res.raise_for_status()
            reply = res.json()["choices"][0]["message"]["content"]
            st.success("AI回答：")
            st.write(reply)
        # 网络超时
        except requests.exceptions.Timeout:
            st.error("网络超时，无法连接AI接口")
        # 无法连接服务器（地址错误、断网）
        except requests.exceptions.ConnectionError:
            st.error("无法连接AI服务，请检查网络或接口地址")
        # 401密钥错误、404地址不存在、500服务故障
        except requests.exceptions.HTTPError as e:
            st.error(f"接口请求失败：{str(e)}，请核对API密钥")
        # 返回JSON格式不对，没有choices字段
        except KeyError:
            st.error("AI返回数据异常，未获取到回答内容")
        # 兜底所有未知错误
        except Exception as e:
            st.error(f"运行异常：{str(e)}")