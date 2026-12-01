from openai import OpenAI
import os

api_key=os.environ.get('OPENAI_API_KEY')
base_url=os.environ.get('OPENAI_API_BASE')

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

def compare(item1: str, item2: str) -> str:
    prompt = (
        f"Compare the two given iPhone models {item1} and {item2} in terms"
        "of the chips used, keep the response short one-liner and name the chip of each model"
        "for example iPhone 13: <chip>, iPhone 17: <chip>"
    )

    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {'role':'user', 'content':prompt},
        ],
        max_tokens=100,
        temperature=0.5,
    )

    return response.choices[0].message.content.strip()

if __name__ == '__main__':
    item1 = 'iphone 13'
    item2 = 'iphone 17'
    response = compare(item1, item2)
    print(response)
