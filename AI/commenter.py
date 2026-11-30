from openai import OpenAI
import os


api_key=os.environ.get('OPENAI_API_KEY')
base_url=os.environ.get('OPENAI_API_BASE')

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

def generate_comment(code_snippet: str) -> str:
    
    prompt = (
        "Write down single line comment or docstring "
        "describing the purpose of the following code snippet\n"
        "Return only comment or docstring.\n\n"
        f"{code_snippet}"
    )
    
    response = client.chat.completions.create(
        model='gpt-5.6-luna',
        messages=[
            {'role':'user', 'content':prompt},
        ],
        max_tokens=50,
        temperature=0.2,
    )

    return response.choices[0].message.content.strip()

if __name__ == '__main__':
    
    code = """def calculate_area(length, width):
    return length * width"""
    
    response = generate_comment(code)
    print(response)
