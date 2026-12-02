# online quiz system in python

print("===============================")
print("   ONLINE QUIZ SYSTEM")
print("===============================")

name=input("Nee peru enti ?")
print(f"\nWelcome {name}! quizz start avutundi...\n")

# questions List
quiz_data = [
    {
        "question":"1.2 + 2 * 2=?",
        "options":["A) 6", "B) 8" ,"c) 4","D) 10"],
        "answer":"A"
    },
    {
        "question": "2. python ni evaru create chesaru?",
        "options":["A) james Gosling", "B) Guido van Rossum", "c) Dennis Ritchie","D) Bjarne stroustrup"],
        "answer":"B"

    },
    {
       "question": "3. HTML full form enti?",
               "options":["A) hyper text markup language", "B) high text machine language", "c) hyper tabular markup language","D) NONE"],
               "answer":"A"
    },
    {
        "question": "4.  oka train lo  60km/hr speed tho velutundi 2 hours lo entha distance velthundi?",
                "options":["A) 100km", "B) 20km", "c) 50km","D) 80km"],
                "answer":"B"
    }
        "question": "5. python lo comment rayadaniki em use chestharu?",
                        "options":["A) //", "B) /* */", "c) #","D) <!-- -->"],
                        "answer":"c"
    },
]
score = 0
for q in quiz_data:
    print(q["question"])
    for opt in q["options"]:
        print(opt)

    user_answer = input("Nee answer (A/B/C/D):").upper()

    if user_answer == q["answer"]:
        print("correct ✅\n")
        score+=1
    else:
        print(f"Wrong! ❌ correct answer:{q['answer']}\n")

print("====================================")
print(f"{name}, Nee final score: {score} / {len(quiz_data)}")
percentage=(score / len(quiz_data)) * 100
print(f"percentage:{percentage}%")


if percentage >=60:
    print("Result: PASS🎉")
else:
    print("Result:FAIL😞 Try Again")
    print("=================================")
