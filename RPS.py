def player(prev_play, opponent_history=[]):
    opponent_history.append(prev_play)

    guess = "R"

    if prev_play == "R":
        guess = "P"
    elif prev_play == "P":
        guess = "S"
    elif prev_play == "S":
        guess = "R"

    return guess
