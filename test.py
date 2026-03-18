from openai import OpenAI

client = OpenAI(
    api_key="Gewu@2024.com",
    base_url="https://chat.gewu2030.com/gpu/qwen35_122b_a10b/v1"
)

response = client.chat.completions.create(
    model="Qwen3.5-122B-A10B",
    messages=[
        {"role": "user", "content": "hi"}
    ],
    max_tokens=1000
)

msg = response.choices[0].message

if msg.content:
    print("最终回答:", msg.content)
elif getattr(msg, "reasoning", None):
    print("思考过程:", msg.reasoning)
else:
    print("❌ 无输出")

print("finish_reason:", response.choices[0].finish_reason)