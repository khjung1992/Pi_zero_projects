# words.txt 파일을 열어서 읽기 모드('r')로 가져옵니다.
with open('words.txt', 'r', encoding='utf-8') as f:
    for line in f:
        # 줄바꿈 기호(\n)를 제거하고 ':' 기준으로 단어와 뜻을 나눕니다.
        word, meaning = line.strip().split(':')
        print(f"단어: {word} / 뜻: {meaning}")
