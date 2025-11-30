import random
hands = ["グー","チョキ","パー"]

player = input("グー/チョキ/パーをえらべ")

computer = random.choice(hands)

print("あなた:",player)
print("敵:",computer)

if player == computer:
    print("あいこだぜ")
elif (player == "グー" and computer == "パー") or \
     (player == "チョキ"and computer == "グー")  or \
     (player == "パー" and computer == "チョキ"):
     print("お前の勝ち")
else:
    print("お前の負け")

