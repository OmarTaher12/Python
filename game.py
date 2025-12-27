import random

name=input("Enter Player's Name: ")
print("Hello ",name)

def rps():
    player_score=0
    computer_score=0
    ready=input("Are You ready to start? (Yes/No)")

    won="You Won!"
    lose="You Lose!"
    rounds_played=0

    rps_game=["Rock","Paper","Scissor"]

    if ready.lower()=="yes":
        print("Let's Goooooooooooo!!")
        while rounds_played<3:
            computer_choice=random.choice(rps_game)
            user_choice=input("Enter Your Choice: ")
            if user_choice.lower()==computer_choice.lower():
                print("Computer's Choice: ",computer_choice)
                print("Equal")

            #1
            elif user_choice.lower()=="rock" and computer_choice.lower()=="scissor":
                print("Computer's Choice :",computer_choice)
                print(won)
                player_score+=1
                rounds_played+=1
                print(f"Current score: you: {player_score} | computer: {computer_score}")

            # 2
            elif user_choice.lower() == "rock" and computer_choice.lower() == "paper":
                print("Computer's Choice: ", computer_choice)
                print(lose)
                computer_score += 1
                rounds_played += 1
                print(f"Current score: you: {player_score} | computer: {computer_score}")

            # 3
            elif user_choice.lower() == "scissors" and computer_choice.lower() == "paper":
                print("Computer's Choice :", computer_choice)
                print(won)
                player_score += 1
                rounds_played += 1
                print(f"Current score: you: {player_score} | computer: {computer_score}")

            # 4
            elif user_choice.lower() == "scissors" and computer_choice.lower() == "rock":
                print("Computer's Choice :", computer_choice)
                print(lose)
                computer_score += 1
                rounds_played += 1
                print(f"Current score: you: {player_score} | computer: {computer_score}")

            # 5
            elif user_choice.lower() == "paper" and computer_choice.lower() == "rock":
                print("Computer's Choice :", computer_choice)
                print(won)
                player_score += 1
                rounds_played += 1
                print(f"Current score: you: {player_score} | computer: {computer_score}")

            # 6
            elif user_choice.lower() == "paper" and computer_choice.lower() == "scissors":
                print("Computer's Choice: ", computer_choice)
                print(lose)
                computer_score += 1
                rounds_played += 1
                print(f"Current score: you: {player_score} | computer: {computer_score}")

            else:
                print("Enter a valid choice")
                continue # then he won't count the round when user enter invalid play



        print("final score:you {} computer {}".format(player_score,computer_score))

        if player_score>computer_score:
            print("You are the overall Winner!!!")

        elif player_score<computer_score:
            print("Computer wins overall")

        else:
            print("It's a Draw")


    else:
        print("Enter a valid choice, Run The game again")



    def againn():
        again=input("Do you want to play again? (Yes/No)")
        if again.lower()=="yes":
            rps()
        elif again.lower()!="no":
            print("Enter valid choice")
            againn()
        else:
            print("Thanks for playing")

    againn()



rps()


