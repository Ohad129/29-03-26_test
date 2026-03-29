def most_common_word(story: tuple[str,...]) -> str:
    """
    the func will get a tuple of sentences and prints how many times the most common word was used
    :param story:
    :return: the most common used word in sentence as string
    """
    counts = {}
    for sentence in story:
        sentence = sentence.lower()
        words = sentence.split()
        for word in words:
            clean_word = ''
            for letter in word:
                if letter.isalpha():
                    clean_word += letter
            if clean_word in counts:
                counts[clean_word] += 1
            else:
                counts[clean_word] = 1

    max_count = -1
    most_common = ''
    for word in counts:
        if counts[word] > max_count:
            max_count = counts[word]
            most_common = word
    print(most_common)
    print(f"{counts[most_common]} times")

    return most_common

story = ("hello world", "hello there- today is sunday",
         "weekend is fun",
         "yes it is"
)
most_common_word(story)

story = (
    "The little fox saw the little bird and the little cat.",
    "The fox was happy because the little bird sang, and the little cat jumped.",
    "The little fox, the little bird, and the little cat became friends."
)
most_common_word(story)