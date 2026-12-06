from zhipuai import ZhipuAI

client = ZhipuAI(api_key="8a11fbc5bda34a2c8a53d1d7262586dc.v4YXOpYXyXEGcZqU")

jilu = []
while True:
    a = input("你有什么问题?如果没有了,请输入1\n")
    if a=="1":
        break        
    jilu.append({"role":"user","content":a})
    response = client.chat.completions.create(      # 打一个电话
        model="glm-4-flash",                        # 指定免费的那个模型
        messages=jilu  # 说的话
    )
    ai_answer = response.choices[0].message.content
    print(f"{ai_answer}")
    jilu.append({"role":"assistant","content":ai_answer})
print("感谢你的使用\n")