import random

nb_turn = int(input("how many turns do you want? "))
score_player = 0
score_computer = 0
options = ("R", "P", "S")

while score_player < nb_turn and score_computer < nb_turn:
    player_choice = input(
        "what do you want to play? [R]ock [P]aper [s]cissors: "
    ).upper()
    while player_choice not in options:
        player_choice = input("valides choices: [R] | [P] | [S] ").upper()
    computer_choice = random.choice(options)
    print(player_choice, " vs ", computer_choice)

    if player_choice == computer_choice:
        print("Egality!")
    elif options.index(player_choice) == (options.index(computer_choice) + 1) % 3:
        score_player += 1
        print("You won this turn")
    else:
        score_computer += 1
        print("computer won this turn")
    print(f"{score_player} vs {score_computer}")

if score_player == nb_turn:
    print("You are the winner")
else:
    print("computer is the winner")
