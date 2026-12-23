def how_much_i_love_you(nb_petals):
    petal_list = ["I love you", "a little", "a lot", "passionately", "madly", "not at all"]

    if nb_petals < len(petal_list):
        return petal_list[nb_petals - 1]

    remainder = nb_petals - len(petal_list)

    remainder = remainder % len(petal_list)

    return petal_list[remainder - 1]
