from openai import OpenAI
import os

api_key=os.environ.get('OPENAI_API_KEY')
base_url=os.environ.get('OPENAI_API_BASE')

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

def extract_keywords(text: str) -> str:
    prompt = (
        'From the provided resume text extract'
        'exactly 5 comma-separated keywords\n\n'
        f'{sample_text}'
    )

    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {'role':'user', 'content':prompt},
        ],
        max_tokens=100,
        temperature=0,
    )

    return response.choices[0].message.content.strip()

if __name__ == '__main__':
    sample_text = 'Experienced DevOps engineer skilled in Python, Kubernetes, Docker, CI/CD pipelines, and cloud automation.'
    response = extract_keywords(sample_text)
    print(response)
