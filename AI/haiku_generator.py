from openai import OpenAI
import os

api_key=os.environ.get('OPENAI_API_KEY')
base_url=os.environ.get('OPENAI_API_BASE')

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

def generate_haiku(topic: str) -> str:
    prompt = (
        'Generate a 3 distinct line haiku about the provided topic'
        'strictly follow the 5-7-5 syllable structure\n\n'
        f'{topic}'
    )

    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {'role':'user', 'content':prompt},
        ],
        max_tokens=200,
        temperature=0.0,
    )

    return response.choices[0].message.content.strip()

if __name__ == '__main__':
    sample_topic = 'sky'
    response = generate_haiku(sample_topic)
    print(response)
