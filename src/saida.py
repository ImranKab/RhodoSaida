import time 
import json
import data
import random
from Levenshtein import ratio

answer = []

engl = {
    "привет": "hello",
    "пока": "пока",
    "спасибо": "thank you/thanks"
}
with open("talk-hello-привет/abduldb", "r") as neu_file:
    content = neu_file.readlines()
while True:
    try:
        user = str(input("\033[0m[Ввод пользователя]-->\033[0m "))
        
        user_analys  = user.split('.')
        
        user_lower = user_analys[0].lower().replace('?', '')
        if "на английском" in user_lower:
            try:
                print(f"\033[31mS.A.I.D.A. => \033[0m", f"\033[34m{engl[user_lower.split()[2]]}\033[0m")
            except KeyError:
                print(f"\033[31mS.A.I.D.A. => \033[0m", f"\033[34mОпа! А я не знаю\033[0m")
        elif user_lower == "что такое что":
            print(f"\033[31mS.A.I.D.A. => \033[0m", f"\033[34m{"Что это что"}\033[0m")
        else:
            count = 0
            for i in user_analys:
                for i in range(len(content)):
                    line = content[i]
                    tokenchik = line.split('\\')
                    qu = tokenchik[0].split('.')
                    an = tokenchik[1].split('.')
                    obj = qu[0].lower()
                    count_ord = 0

                    for i in user_lower:
                        count_ord += ord(i)/4
                    count_ord1 = 0
                    for j in obj:
                        count_ord1 += ord(j)/4
                    #if user_analys[count] in qu:
                    if ratio(user_lower, obj) > 0.833333333:
                        count_answers = 0
                        for i in an:
                            count_answers+=1
                        answer.append(an[random.randint(0, count_answers-1)])
                count += 1
            print(f"\033[31mS.A.I.D.A. => \033[0m", f"\033[34m{''.join(answer)}\033[0m")
            answer = []
    except KeyboardInterrupt:
        print(f"\033[31mS.A.I.D.A. => \033[0m", f"\033[34m Пока!\033[0m")
        break
