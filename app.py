from flask import Flask, render_template, request
import re
import time

app = Flask(__name__)

def check_phishing(url):
    suspicious_keywords = ['login', 'verify', 'update', 'bank', 'account', 'secure']

    score = 0

    if len(url) > 75:
        score += 1

    if "@" in url or "-" in url:
        score += 1

    for word in suspicious_keywords:
        if word in url.lower():
            score += 1

    if score >= 2:
        return "⚠️ Warning: This is a bad  and phishing website"
    else:
        return "✅ Safe: This is a good and healthy website"


@app.route('/', methods=['GET', 'POST'])
def index():
    result = None

    if request.method == 'POST':
        url = request.form.get('url')

        if not url:
            result = "Please enter a URL"
        else:
            cleaned_url = re.sub(r'^https?://(www\.)?', '', url)

            time.sleep(1)  # Fake ML processing delay
            result = check_phishing(cleaned_url)

    return render_template('index.html', result=result)


if __name__ == '__main__':
    app.run()
