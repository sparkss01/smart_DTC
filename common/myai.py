import os
from openai import OpenAI


def ask_ai(messages):
    maxtime = 3
    for a in range(0, maxtime):
        try:
            my_client = OpenAI(
                api_key=os.getenv("DASHSCOPE_API_KEY"),
                base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
            )
            result = my_client.chat.completions.create(
                model="qwen-plus",
                messages=messages
            )
            return result.choices[0].message.content
            break
        except Exception as e:
            print(f"这是第{a+1}次尝试，失败。失败原因是{e}")
