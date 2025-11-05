# Task 01 – Writing Better Prompts

vague_prompts = [
    "Explain climate change.",
    "Tell me about AI.",
    "Write about a car."
]

improved_prompts = [
    "Explain climate change in 3 bullet points for a 12-year-old student.",
    "Describe how Artificial Intelligence helps in daily life with two practical examples.",
    "Write a 100-word description of an electric car focusing on sustainability."
]

for i, prompt in enumerate(improved_prompts):
    print(f"\n🧩 Improved Prompt {i+1}: {prompt}\n")
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    print(response.choices[0].message.content)
