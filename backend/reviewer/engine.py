import openai
import requests

def fetch_diff(diff_url):
    headers = {'Accept': 'application/vnd.github.v3.diff'}
    response = requests.get(diff_url, headers=headers)
    return response.text

def generate_review(diff_url):
    diff = fetch_diff(diff_url)
    prompt = f"Review this GitHub pull request diff and suggest improvements:
{diff}"
    completion = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message["content"]
