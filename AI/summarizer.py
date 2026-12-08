from openai import OpenAI
import os

api_key=os.environ.get('OPENAI_API_KEY')
base_url=os.environ.get('OPENAI_API_BASE')

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

def summarize(text: str) -> str:
    prompt = (
        'Generate a single line summary about the provided paragraph\n\n'
        f'{text}'
    )

    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {'role':'user', 'content':prompt},
        ],
        max_tokens=80,
        temperature=0.5,
    )

    return response.choices[0].message.content.strip()

if __name__ == '__main__':
    sample_topic = 'Artificial Intelligence enables machines to mimic human intelligence, performing tasks such as learning, problem-solving, and decision-making with increasing accuracy.'
    response = summarize(sample_topic)
    print(response)
