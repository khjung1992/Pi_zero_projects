from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

HTML_TEMPLATE = '''
<style>
    body {
        background-color: #2e2e2e;
        color: #e0e0e0;
        font-family: sans-serif;
    }
    input {
        background-color: #444;
        color: white;
        border: 1px solid #666;
    }
    button {
        cursor: pointer;
    }
</style>
<h1>영어 단어장</h1>
<form action="/add" method="post">
    <input type="text" name="word" placeholder="단어" required>
    <input type="text" name="meaning" placeholder="뜻" required>
    <button type="submit">추가</button>
</form>
<hr>
<ul>
    {% for word, meaning in words %}
        <div style="border:1px solid #ccc; padding:10px; margin:10px; width:250px;">
            <h3>{{ word }}</h3>
            <button onclick="document.getElementById('meaning_{{ loop.index }}').style.display='block'">뜻 보기</button>
            <p id="meaning_{{ loop.index }}" style="display:none; color:blue;">{{ meaning }}</p>
            
            <form action="/delete/{{ loop.index0 }}" method="post" onsubmit="return confirm('정말 삭제하시겠습니까?');">
                <button type="submit" style="color:red; margin-top:10px;">삭제</button>
            </form>
        </div>
    {% endfor %}
</ul>
'''

@app.route('/')
def index():
    word_list = []
    # 파일이 없을 경우를 대비해 예외 처리 추가
    try:
        with open('words.txt', 'r', encoding='utf-8') as f:
            for line in f:
                if ':' in line:
                    word, meaning = line.strip().split(':')
                    word_list.append((word, meaning))
    except FileNotFoundError:
        pass
    return render_template_string(HTML_TEMPLATE, words=word_list)

@app.route('/add', methods=['POST'])
def add():
    word = request.form.get('word')
    meaning = request.form.get('meaning')
    with open('words.txt', 'a', encoding='utf-8') as f:
        f.write(f"{word}:{meaning}\n")
    return redirect('/')

@app.route('/delete/<int:index>', methods=['POST'])
def delete(index):
    try:
        with open('words.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        with open('words.txt', 'w', encoding='utf-8') as f:
            for i, line in enumerate(lines):
                if i != index:
                    f.write(line)
    except FileNotFoundError:
        pass
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
