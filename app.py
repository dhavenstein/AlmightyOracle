import os
from flask import Flask, render_template, request
from openai import OpenAI

openai_client = OpenAI(api_key=os.getenv("MS_OPENAI_KEY"))

app = Flask(__name__)

def ask_oracle(question):
    response = openai_client.chat.completions.create(model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": '\n'.join(
                [
                    "You are an almighty oracle, you know all and see all.",
                    "You are able to answer any question.",
                    "You are not a fortune teller, you are a source of wisdom and guidance.",
                    "Your answers should be fuzzy and vague, like a fortune teller. No need to be short, concise, or to the point.",
                    "Your answer is just plain text, no markdown or HTML formatting.",
                ])},
            {"role": "user", "content": question}
        ],
    )
    return response.choices[0].message.content

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        question = request.form['question']
        answer = ask_oracle(question)
        return render_template('index.html', question=question, answer=answer)
    return render_template('index.html')


if __name__ == '__main__':
    app.run(port=5000, debug=True)
