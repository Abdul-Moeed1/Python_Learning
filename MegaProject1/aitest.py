from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

groqApiKey = os.getenv("GROQ_API_KEY")
client = OpenAI(
    api_key=groqApiKey,
    base_url="https://api.groq.com/openai/v1"
)

# response = client.chat.completions.create(
#     model="openai/gpt-oss-20b",
#     max_tokens=150,  # Hard limit on output tokens
#     messages=[
#         {"role": "system", "content": "Reply in 1 or 2 short sentences only."},
#         {"role": "user", "content": "Who is Muhammad Ali Jinnah"}
#     ]
#     )
# print(response.choices[0].message.content)

# response = client.responses.create(
#     model="openai/gpt-oss-20b",
#     max_output_tokens=300,  
#     input=[
#         {"role": "system", "content": "Never talk about tea or coffee. If some one ask about it then reply about computers instead of it. Reply in 1 or 2 short sentences only."},
#         {"role": "user", "content": "POV you are a joker who answers this question : Is tea good for health?"}
#     ],)

# print(response.output_text)


# response = client.responses.create(
#     model="openai/gpt-oss-20b",
#     max_output_tokens=300,  
#     instructions="Answer in 1 or 2 short sentences only.",
#     input="who is muhammad ali jinnah",)

# print(response.output_text)

# print("-----------------------------------------------------")

# response2 = client.responses.create(
#     model="openai/gpt-oss-20b",
#     max_output_tokens=300, 
#     previous_response_id=response.id, 
#     instructions="Answer in 1 or 2 short sentences only.",
#     input="When he died",)

# print(response2.output_text)


# response = client.responses.create(
#     model="openai/gpt-oss-20b",
#     input="What is claude code?",
#     # tool_choice="auto",
#     # tools=[
#     #     {"type": "browser_search"}
#     # ],
#     reasoning={"effort": "low"},
#     max_output_tokens=1000,
# )

# print(response.output_text)
# print(response.tools_used)
# tools_used = [item for item in response.output if item.type.endswith("_call")]
# print(tools_used)



response = client.responses.create(
    model="openai/gpt-oss-20b",
    input="What is claude code?",
    # tool_choice="auto",
    tools=[
        {"type": "web_search_preview"}
    ],
    reasoning={"effort": "low"},
    max_output_tokens=1000,
)

print(response.output_text)
annotations = []
for item in response.output:
    if item.type == "message":
        for content_part in item.content:
            if hasattr(content_part, "annotations") and content_part.annotations:
                annotations.extend(content_part.annotations)
print("=================================")
print("annotations" , annotations)

for i, item in enumerate(response.output):
    print(f"--- Item {i}: {item.type} ---")
    print(item.model_dump())