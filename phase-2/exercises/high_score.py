while True:
    score = input("Enter a game score: ").strip().lower()

    if score == "stop":
        print("Game session ended!")
        break
    else:
        if int(score) > 100:
            print("Wow! That’s a new high score!")
        else:
            print("Good try, keep playing!")
