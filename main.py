import random
vocable_list = [("hund", "dog"), ("katze", "cat"), ("haus", "house")]

def add_vocab():
    german = input("What german word would you like to index?").lower
    english = input("What is the cooherant translation to that, in english?").lower
    vocable_list.append((german, english)) 
    print(f"Saved: {german} = {english}")
    
def quiz():
    queue = vocable_list.copy()
    random.shuffle(queue)
    for german,english in vocable_list :
        answer = input(f"What is the meaning of {german} in english?")
        if answer.lower() == english:
            print("You're correct!")
        else : 
            print("That's incorrect!")
    print("Your answerd all questions") 
    
while True:
    choice = input("\n1 = add vocab, 2 = quiz, 3 = quit: ")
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
