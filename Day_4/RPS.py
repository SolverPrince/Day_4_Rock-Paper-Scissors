import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game=[rock,paper,scissors]
is_over=False
sc=0
while not is_over:
    user_choice=int(input(f"0 for {rock} 1 for {paper} 2 for {scissors}"))
    print(game[user_choice])
    comp_choice= random.randint(0,1)
    print(game[comp_choice])
    if comp_choice==user_choice:
        print("Its a draw!")
    elif user_choice==0 and comp_choice==2 or user_choice==1 and comp_choice==0 or user_choice== 2 and comp_choice==1:
        print("You win")
        sc+=1
        print(f"your score is {sc}")
    else:
        print("computer win")
        is_over =True