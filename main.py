import random
import time 
vocable_list = [("hund", "dog"), ("katze", "cat"), ("haus", "house")]
def delay(seconds: float) -> None:
    time.sleep(seconds)

print("Hello user!")
username = input("How would you like to be called?\n—>")
print(f"Okay, You'll be called {username} from now on")
delay(0.8)
def add_vocab():
    german = input("What german word would you like to index?\n—> ").lower()
    english = input("What is the cooherant translation to that, in english?\n—> ").lower()
    vocable_list.append((german, english)) 
    print(f"Saved: {german} = {english}")
    
def quiz():
    queue = vocable_list.copy()
    random.shuffle(queue)
    for german,english in vocable_list :
        print(f"What is the meaning of {german} in english?")
        answer = input("-> ")
        if answer.lower() == english:
            print("You're correct!")
        else : 
            print("That's incorrect!")
    print("Your answerd all questions") 
    
while True:
    choice = input("1 = add vocab, 2 = quiz, 3 = quit: ")
    if choice == "1":
        add_vocab()
    elif choice == "2":
        quiz()
    elif choice == "3":
        break





#random.shuffle(vocable_list) 
#for german,english in vocable_list :
#    answer = input(f"Was heist {german} in English?")
#    if answer.lower() == english: 
#       print("That's right!")
#    else : 
#        print("Wrong!")
