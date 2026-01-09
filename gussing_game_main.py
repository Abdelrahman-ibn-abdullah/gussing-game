import guessing_gameclass

guessing_gameclass.game.welcome_message()


namePlayer = input("enter the player name : ")
the_player = guessing_gameclass.player(namePlayer)
the_game = guessing_gameclass.game(the_player.nameofplayer)
computerName = the_game.nameOfpc

while True:
    answer = guessing_gameclass.game.start_or_exist()
    if answer:
        computer_choise = the_game.play(the_game.whos_turn("c"))
        print("ur got 3 chances only ")
        for _ in range(3):
            player_choise = the_game.play(the_game.whos_turn("u"))
            the_game.show_the_players_input(player_choise,the_game.whos_turn("u"))

            matching = the_game.check_matching(player_choise, computer_choise)
            the_game.the_result(matching, computer_choise, player_choise)
            the_game.hint(matching, computer_choise)
            if matching:
                break
    else:
        break




 