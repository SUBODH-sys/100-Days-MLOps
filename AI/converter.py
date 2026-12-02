from openai import OpenAI
import os

api_key=os.environ.get('OPENAI_API_KEY')
base_url=os.environ.get('OPENAI_API_BASE')

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

def convert_to_bullets(text: str) -> str:
    
    prompt = ("Convert the below provided paragraph into"
    "short, meaningful bullet points.\n\n"
    f"{text}"
    )
    
    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {'role':'user', 'content':prompt},
        ],
        max_tokens=150,
        temperature=0.1,
    )

    return response.choices[0].message.content.strip()


if __name__ == '__main__':
    sample_text = """Artificial Intelligence is transforming industries
    by automating tasks, improving decision-making, and enabling new innovations across
    healthcare, finance, and education."""

    response = convert_to_bullets(sample_text)
    print(response)
