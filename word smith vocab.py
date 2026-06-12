import random
vocab= {
    "forest": "an area full of trees",
    "python": "a programming language",
    "holiday": "a day off from work",
    "calculator": "a machine which does arithmetic operations",
    "ocean": "a very large body of water",
    "rapid": "very fast",
    "ancient": "very old",
    "dozen": "pack/group of 12",
    "brave": "showing courage",
    "happy": "feeling of joy ",
    "Solid": "something rigid or tuff",
}

def display_word():
    print("\n------ Vocabulary Words ------")
    count=1
    for word, meaning in vocab.items():
        print(str(count)+".", word, ":", meaning)
        count+=1

def search_word():
    user_word = input("\nEnter word to search: ").lower()
    if user_word in vocab:
        print("\n Meaning: ", vocab[user_word])
    else:
        print("\n The word not found.")

def add_new_word():
    new=input("\nEnter the new word")
    meanings = input("Enter meaning/synonym: ")
    meaning=meanings.lower()
    new_word=new.lower()
    if new_word in vocab:
        print("\nWord already exists.")
    else:
        vocab[new_word]= meaning
        print("\n Word added successfully")

def play_scramble():
    print("\n====== WORD SCRAMBLE GAME ======")
    word = random.choice(list(vocab.keys()))
    letters= list(word)
    random.shuffle(letters)
    scrambled = "".join(letters)
    print("\n Guess the word:")
    print("Scrambled word", scrambled)
    attempt = 3
    while attempt >0:
        guess=input("\nEnter your guess:").lower()
        if guess == word:
            print("\n Correct! You'r guess is right.")
            break
        else:
            attempt -=1
            if attempt>0:
             print("Wrong guess.")
             print("Attempts left:", attempt)
            else:
              print("\n No attempts left.")
              print("\n The correct word was:", word)
def take_quiz():
    print("\n========QUIZ TIME========")
    score=0
    word=list(vocab.keys())
    random.shuffle(word)
    total_questions = min(5, len(word))
    for i in range(total_questions):
        current_word = word[i]
        print("\n Question",i+1)
        print("\nwhat is the meaning of the current word", current_word)
        answer=input("Enter your answer:").lower()
        real_answer= vocab[current_word].lower()
        if answer in real_answer or real_answer in answer:
            print("Correct answer.")
            score+=1
        else:
            print("Wrong answer.")
            print("correct meaning : ", vocab[current_word])
    print("\n====== QUIZ RESULT ======")
    print("Your score:",score, "/", total_questions)
    percentage= score *100 /total_questions 
    print("Percentage",percentage,"%")
    if score ==  total_questions:
        print("Excellent work!!!")
    elif score<3:
        print("Good job!")
    else:
        print("Practice more.")
    
while True:
    print("===============================")
    print("\n WORD-SMITH VOCAB BUILDER")
    print("===============================")

    print("1. View vocab meanings.")
    print("2. Search a word meaning.")
    print("3. Add a new word to the vocab.")
    print("4. Play scrambled word.")
    print("5. Take vocab quiz.")
    print("6. Exit the program!")
    
    choice=(input("\nEnter your choice:"))
    if choice == "1":
        display_word()
    elif choice == "2":
        search_word()
    elif choice == "3":
        add_new_word()
    elif choice == "4":
        play_scramble()
    elif choice =="5":
        take_quiz()
    elif choice=="6":
        print("\nExiting program...")
        print("\n Program exited successfully.")
        break
    else:
        print("\nInvalid choice please pick carefully.")