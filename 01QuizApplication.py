# ================ Quiz Application - 01 ================ #
quizz = {
  "question_1" : {
    "question" : "1. What does type(10 / 2) return in Python?", 
    "option" : ['a) int', 
          'b) float', 
          'c) str', 
          'd) bool'],
    "answer" : "b"
  },

  "question_2" : {
      "question" : "2. Given nums = [10, 20, 30, 40], what is nums[-1]?", 
      "option" : ['a) 10', 'b) 20', 'c) 30', 'd) 40'],
      "answer" : "d"
    },

  "question_3" : {
        "question" : "3. What is the output of 2 + 3 * 4?", 
        "option" : ['a) 20', 'b) 14', 'c) 24', 'd) 18'],
        "answer" : "b"
    },

  "question_4" : {
          "question" : """4. Which method safely fetches a value from a dictionary
without raising a KeyError if the key is missing""", 
          "option" : ['a) .fetch()', 'b) .find()', 'c) .get()', 'd) .lookup()'],
          "answer" : "c"
    },

  "question_5" : {
            "question" : '5. What does 5 == "5" evaluate to in Python?', 
            "option" : ['a) True', 'b) False', 'c) TypeError', 'd) None'],
            "answer" : "b"
      },

}

total_question = len(quizz)
highest_score = 0

while True :
  score = 0

  for key, value in quizz.items():
    print(value["question"])

    for val in value["option"]:
      print(val)
    ans = input("Enter options from above a/b/c/d :").lower()
    while ans not in ["a", "b", "c", "d"]:
      print ("Please Enter Valid Input")
      ans = input("Enter options from above a/b/c/d :").lower()
    if ans == value["answer"]:
      score = score + 1
      print("Correct ")
      print("Your Current Score :",score)
      print("")
    else :
      print("Incorrect")
      print("Your Current Score :",score)
      print("")
  

  print(" =========== SCORE CARD ============ ")
  print("")
  print(f"Your Score is {score} out of {total_question}")
  if score >= 4 :
    print ("Excellent")
  elif score >= 3 :
    print ("Good")
  else :
    print ("Good Try ! do better practice....!")
  
  if score > highest_score:
    highest_score = score
    print("Your Best Score :", highest_score)

  percentage = (score / total_question) * 100
  print(f"{percentage}%")

  print("")
  print("=====================================")

  
  choice = input("Do you want to play again? (yes/no): ")
  while choice.lower() not in ["yes", "no"]:
    print("Enter Valid Input :")
    choice = input("Do you want to play again? (yes/no): ")
  if choice.lower() == "no":
    break
