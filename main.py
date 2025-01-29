# To get the sound for 'c'
def get_c_sound(word, index):
    # 'c' sounds like /s/ when followed by 'e', 'i', or 'y'
    if index + 1 < len(word) and word[index + 1] in {'e', 'i', 'y'}:
        return '/s/'
    else:
        return '/k/'

# To get the sound for 'e'
def get_e_sound(word, index):
    # 'e' sounds like /iː/ at the end of a word or in a silent 'e' position
    if index == len(word) - 1 or (index + 1 < len(word) and word[index + 1] == ' '):
        return '/iː/'
    else:
        return '/ɛ/'

# To get the sound for 'g'
def get_g_sound(word, index):
    # 'g' sounds like /dʒ/ when followed by 'e', 'i', or 'y'
    if index + 1 < len(word) and word[index + 1] in {'e', 'i', 'y'}:
        return '/dʒ/'
    else:
        return '/ɡ/'

# To get the sound for 'i'
def get_i_sound(word, index):
    # 'i' sounds like /aɪ/ at the end of a word or before a consonant
    if index == len(word) - 1 or (index + 1 < len(word) and word[index + 1] not in {'a', 'e', 'i', 'o', 'u'}):
        return '/aɪ/'
    else:
        return '/ɪ/'

# To get the sound for 'o'
def get_o_sound(word, index):
    # 'o' sounds like /oʊ/ at the end of a word or in an open syllable
    if index == len(word) - 1 or (index + 1 < len(word) and word[index + 1] == ' '):
        return '/oʊ/'
    # 'o' sounds like /ʌ/ in some words (e.g., "come," "love")
    elif word[index:index+3] in {'ome', 'ove'}:
        return '/ʌ/'
    # 'o' sounds like /ɒ/ in a closed syllable
    else:
        return '/ɒ/'

# To get the sound for 's'
def get_s_sound(word, index):
    # 's' sounds like /z/ when between two vowels or at the end of a word after a vowel
    if (index > 0 and word[index - 1] in {'a', 'e', 'i', 'o', 'u'}) and (
        index + 1 >= len(word) or word[index + 1] in {'a', 'e', 'i', 'o', 'u'}
    ):
        return '/z/'
    else:
        return '/s/'

# To get the sound for 'u'
def get_u_sound(word, index):
    # 'u' sounds like /juː/ at the beginning of a word or after certain consonants
    if index == 0 or (index > 0 and word[index - 1] in {'n', 't', 'd'}):
        return '/juː/'
    # 'u' sounds like /ʊ/ in some words (e.g., "put," "full")
    elif word[index:index+3] in {'put', 'ull'}:
        return '/ʊ/'
    # 'u' sounds like /ʌ/ in a closed syllable
    else:
        return '/ʌ/'

# To get the sound for 'x'
def get_x_sound(word, index):
    # 'x' sounds like /ɡz/ when followed by a stressed vowel (e.g., "exam")
    if index + 1 < len(word) and word[index + 1] in {'a', 'e', 'i', 'o', 'u'}:
        return '/ɡz/'
    else:
        return '/ks/'

# To get the sound for 'y'
def get_y_sound(word, index):
    # 'y' sounds like /j/ at the beginning of a word or before a vowel
    if index == 0 or (index + 1 < len(word) and word[index + 1] in {'a', 'e', 'i', 'o', 'u'}):
        return '/j/'
    else:
        return '/aɪ/'



# Letters and phonetic symbols
phonetic_symbols = {
    'a': '/eɪ/',
    'b': '/b/',
    'c': get_c_sound,  
    'd': '/d/',
    'e': get_e_sound,  
    'f': '/f/',
    'g': get_g_sound,  
    'h': '/h/',
    'i': get_i_sound,  
    'j': '/dʒ/',
    'k': '/k/',
    'l': '/l/',
    'm': '/m/',
    'n': '/n/',
    'o': get_o_sound,
    'p': '/p/',
    'q': '/kw/',
    'r': '/r/',
    's': get_s_sound,  
    't': '/t/',
    'u': get_u_sound,
    'v': '/v/',
    'w': '/w/',
    'x': get_x_sound,  
    'y': get_y_sound,  
    'z': '/z/'
}

def translate_to_phonetic(word):
    
    word = word.lower()
    phonetic_translation = []
    
    
    for index, char in enumerate(word):
        if char in phonetic_symbols:
            
            if callable(phonetic_symbols[char]):
                phonetic_translation.append(phonetic_symbols[char](word, index))
            else:
                phonetic_translation.append(phonetic_symbols[char])
        else:
            
            phonetic_translation.append(char)
    
    
    return ' '.join(phonetic_translation)


word = input("Enter an English word: ")
phonetic_word = translate_to_phonetic(word)
print(f"Phonetic translation: {phonetic_word}")