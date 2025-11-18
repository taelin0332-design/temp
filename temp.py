
with open("output_input.txt", 'a', encoding="utf-8") as f:
    while True:
        text = input("저장할 내용을 입력해 주세요(종료 - z) : ")
        if text == 'z' or text == 'Z':
            break
        f.write(text + '\n')