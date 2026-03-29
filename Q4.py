def any_duplicates():
    """
    the function receives input from user and prints if there were any duplicates
    :return:
    """
    words = []
    # do strip and lower
    print("enter words endlessly until the input quit")
    while True:
        word = input("Enter string: ")
        if word == 'stop':
            break
        word.strip()
        word.lower()
        words.append(word)
    is_duplicate = False
    for i in words:
        if words.count(i) > 1:
            is_duplicate = True
    if is_duplicate:
        print("There were duplicates")
    else:
        print("there were no duplicates")

any_duplicates()