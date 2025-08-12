from openai import OpenAI

client = OpenAI()


def summarize(messages):
    if not messages:
        return ""
    text = "\n".join(f"{m['role']}: {m['content']}" for m in messages)
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Summarize the conversation."},
            {"role": "user", "content": text},
        ],
    )
    return completion.choices[0].message.content
