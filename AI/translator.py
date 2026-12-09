from openai import OpenAI
import os

api_key=os.environ.get('OPENAI_API_KEY')
base_url=os.environ.get('OPENAI_API_BASE')

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

def translate_to_language(text: str, language: str) -> str:
    prompt = (
        'Translate the provided English text into'
        'another language given below\n\n'
        f'{text}\n\n'
        f'translate into {language}'
    )

    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {'role':'user', 'content':prompt},
        ],
        max_tokens=100,
        temperature=0.7,
    )

    return response.choices[0].message.content.strip()


if __name__ == '__main__':
    sample = 'Good morning, how are you?'
    lang = 'Spanish & French'
    response = translate_to_language(sample, lang)
    print(response)
