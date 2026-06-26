import random

user_score = 0
comp_score = 0
opt = ["rock", "scissor", "paper"]
 
while True:
    i = input("Rock/Paper/Scissor or q(quit)??").lower()
    if i == 'q':
        break
    if i not in  opt:
        continue
    random_num= random.randint(0,2)
    comp_pick = opt[random_num]
    print("Computer picked",comp_pick+'.')
    if i == 'rock' and comp_pick =='scissor':
        print("you won")
        user_score += 1
        
    elif i == 'scissor' and comp_pick =='paper':
        print("you won")
        user_score += 1 
        
    elif i == 'paper' and comp_pick =='rock':
        print("you won")
        user_score += 1

    else:
        print("YOu Lost!!")
        comp_score +=1

    print("You won",user_score,"times.")
    print("Computer Winns",comp_score,"times.")

print("Have a nice Day.. SayoNara")
        




    