from openai import OpenAI
import os

api_key=os.environ.get('OPENAI_API_KEY')
base_url=os.environ.get('OPENAI_API_BASE')

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

def rewrite_email(text: str) -> str:
    prompt = (
        'Rewrite the provided email text'
        'politely and professionally\n\n'
        f'{text}'
    )

    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {'role':'user', 'content':prompt},
        ],
        max_tokens=60,
        temperature=0.1,
    )

    return response.choices[0].message.content.strip()

if __name__ == '__main__':
    sample_text = 'hey send me that report asap'
    response = rewrite_email(sample_text)
    print(response)
