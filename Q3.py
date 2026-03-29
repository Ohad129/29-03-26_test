def snake_to_camel(text: str) -> str:
    """
    the function converts snake camel string into camel case string
    :param text:
    :return: camel case string
    """
    letters = list(text)
    for letter in range (len(text)):
        if letters[letter] == '_':
            letters[letter + 1] = letters[letter + 1].upper()
    while '_' in letters:
        letters.remove('_')
    camel = ''.join(letters)
    return camel



print(snake_to_camel('hello_python'))
print(snake_to_camel('my_variable_name'))
print(snake_to_camel('python'))
print(snake_to_camel('a_b_c_d'))