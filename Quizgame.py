print("========================")
print("    PYTHON QUIZ GAME    ")
print("========================")


name = input("Enter your name: ")

print(f"\nWelcome {name}!")
print("Let's start the quiz\n")

questions =[
    {        
        "Question" : "Which one is the vowel here?",
        "options" : ["A.v", "B.o", "C.d", "D.m"],
        "Answer" : "B"
    },
    
    {
        "Question" : "What is the capital of Pakistan?",
        "options": ["A.Karachi", "B.Peshawer", "C.Islamabad", "D.Lahore"],
        "Answer" : "C"
    },
    
    {
        "Question" : "What is the colour of the flag of Pakistan?",
        "options": ["A.Green & white", "B.Black & white", "C.Red & green", "D.Blue & white"],
        "Answer" : "A"
    }
]  

'''print(questions[0]["Q-1"])
print(questions[0]["options"])
answer = input("Enter your answer: ").strip().upper()
if answer == questions[0]['Answer'].strip().upper():
    print("The answer is correct!") 
else:
    print("The answer is incorrect!")
if answer != questions[0]['Answer']:
    print(f"The answer of q-1 is: " + questions[0]['Answer'])


print(questions[1]["Q-2"])
print(questions[1]["options"])
answer = input("Enter your answer: ").strip().upper()
if answer == questions[1]['Answer'].strip().upper():
    print("The answer is correct!")
else:
    print("The answer is incorrect!")
if answer != questions[1]['Answer']:
    print(f"The answer of q-2 is: " + questions[1]['Answer'])


print(questions[2]["Q-3"])
print(questions[2]["options"])
answer = input("Enter your answer: ").strip().upper()
if answer == questions[2]['Answer'].strip().upper():
    print("The answer is correct!")
else:
    print("The answer is incorrect!")
if answer != questions[2]['Answer']:
    print(f"The answer of q-3 is: " + questions[2]['Answer'])'''
    
score = 0    

for question in questions:
    print(question["Question"])
    
    for option in question["options"]:
        print(option)
        
    user_answer = input("\nEnter your answer (A/B/C/D): ").upper()

    if user_answer == question["Answer"]:
        print("\nCorrect answer!\n")
        score += 1
    else:
        print("\nWrong answer! The correct answer is: " + question["Answer"] + "\n")
        
print("QUIZ COMPLETED!")
print(f"Your final score is: {score}/{len(questions)}")

print("----------")