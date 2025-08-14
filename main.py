# import os
# from openai import OpenAI
# import anthropic
# from difflib import unified_diff
# from datetime import datetime

# # ==========================
# # SET YOUR API KEYS HERE
# # ==========================
# OPENAI_API_KEY = "your_openai_api_key"
# CLAUDE_API_KEY = "your_claude_api_key"

# # Set environment variables (optional)
# os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
# os.environ["ANTHROPIC_API_KEY"] = CLAUDE_API_KEY

# # ==========================
# # LLM API CALL FUNCTIONS
# # ==========================
# def get_chatgpt_response(prompt):
#     client = OpenAI(api_key=OPENAI_API_KEY)
#     completion = client.chat.completions.create(
#         model="gpt-4o-mini",  # Change to gpt-4o or gpt-3.5-turbo if preferred
#         messages=[
#             {"role": "system", "content": "You are a helpful assistant."},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.7
#     )
#     return completion.choices[0].message.content.strip()

# def get_claude_response(prompt):
#     client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)
#     completion = client.messages.create(
#         model="claude-3-opus-20240229",  # You can use claude-3-sonnet or claude-3-haiku
#         max_tokens=500,
#         messages=[
#             {"role": "user", "content": prompt}
#         ]
#     )
#     return completion.content[0].text.strip()

# # ==========================
# # MARKDOWN COMPARISON FUNCTION
# # ==========================
# def compare_responses(resp1, resp2, label1="ChatGPT", label2="ClaudeAI", output_file="comparison.md"):
#     diff = unified_diff(
#         resp1.splitlines(),
#         resp2.splitlines(),
#         fromfile=label1,
#         tofile=label2,
#         lineterm=""
#     )

#     md_content = f"# LLM Response Comparison\n\n"
#     md_content += f"**Question:** Explain quantum computing to a 10-year-old\n\n"
#     md_content += f"## {label1} Response\n```\n{resp1}\n```\n"
#     md_content += f"## {label2} Response\n```\n{resp2}\n```\n"
#     md_content += f"## Differences\n```diff\n" + "\n".join(diff) + "\n```\n"
#     md_content += f"_Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n"

#     with open(output_file, "w", encoding="utf-8") as f:
#         f.write(md_content)

#     print(f"✅ Comparison saved to {output_file}")

# # ==========================
# # MAIN SCRIPT
# # ==========================
# if __name__ == "__main__":
#     question = "Explain quantum computing to a 10-year-old"

#     print("🔹 Getting ChatGPT response...")
#     chatgpt_resp = get_chatgpt_response(question)

#     print("🔹 Getting Claude response...")
#     claude_resp = get_claude_response(question)

#     print("🔹 Comparing responses...")
#     compare_responses(chatgpt_resp, claude_resp)



import openai
import anthropic
from datetime import datetime
from openai import OpenAI

# Set your API keys here
OPENAI_API_KEY = "your-openapi-api-key"
ANTHROPIC_API_KEY = "your-anthropic-api-key"

PROMPT = "Explain quantum computing to a 10-year-old"

# Get ChatGPT response
def get_chatgpt_response(prompt):
    client = OpenAI(api_key=OPENAI_API_KEY)
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",  # Free tier model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error from ChatGPT: {e}"

# Get Claude response
def get_claude_response(prompt):
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    try:
        # This call should use anthropic API syntax, but kept here for consistency
        response = client.messages.create(
            model="claude-3-sonnet-20240229",
            system="You're a helpful and fun teacher for kids.",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=0.7
        )
        return response.content[0].text.strip()
    except Exception as e:
        return f"Error from Claude: {e}"

# Compare and write to Markdown file
def save_responses_to_md(claude_response, chatgpt_response, prompt):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "ai_response_comparison.md"
    
    comparison = compare_responses(claude_response, chatgpt_response)
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# AI Response Comparison\n\n")
        f.write(f"**Prompt:** {prompt}\n\n")
        f.write(f"**Timestamp:** {timestamp}\n\n")
        
        f.write("## Claude AI Response\n")
        f.write(f"{claude_response}\n\n")
        
        f.write("## ChatGPT Response\n")
        f.write(f"{chatgpt_response}\n\n")
        
        f.write("## Comparison Summary\n")
        f.write(f"{comparison}\n")
    
    print(f"Responses saved to '{filename}'.")

# Basic comparison function
def compare_responses(claude, chatgpt):
    len_claude = len(claude.split())
    len_chatgpt = len(chatgpt.split())

    comparison = [
        f"- Claude response word count: **{len_claude}**",
        f"- ChatGPT response word count: **{len_chatgpt}**"
    ]

    return "\n".join(comparison)

# Main
if __name__ == "__main__":
    print("Getting responses from AI models...")

    claude_response = get_claude_response(PROMPT)
    chatgpt_response = get_chatgpt_response(PROMPT)

    save_responses_to_md(claude_response, chatgpt_response, PROMPT)