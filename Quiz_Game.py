quiz = {
    "which is the dynamic language?(python/java)":"python",
    "who developed python?":"Guido ven Rossum",
    "what is 10 * 12":"120",
    "which keyword is used to define a function in python?":"def",
    "Is python case-sensitive when dealing with identifiers?(Yes/no)":"yes"
    }
score = 0

print('welcome to the python Quiz Game!🎮\n')
for question,answer in quiz.items():
    print(question)
    user_answer = input("enter your answer: ")

    if user_answer.strip().casefold() == answer.strip().casefold():
        print("✅ correct!\n")
        score+=1
    else:
        print(f"❌ wrong! the correct answer is {answer}\n")
print("👉 Quiz completed!👈")
print(f"your final score is {score}/{len(quiz)}")

if score == len(quiz):
    print("🏆 Excellent! perfect score!")
elif score >= 3:
    print("👍 good job! you did well.")
else:
    print("😅 keep practicing ! you will get better.")

 