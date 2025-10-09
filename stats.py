def get_book_text (file_path):
    with open(file_path) as target_book:
        file_contents = target_book.read()
    return file_contents

def get_word_count (book):
    return len(book.split())

def get_character_count (book):
    characters = {}

    for char in book.lower():
        characters.setdefault(char, 0)
        characters[char] += 1
        
    return characters

def sort_on(items):
    return items["num"]

def sort_characters (character_count):
    characters = [] 
    for char, num in character_count.items():
        characters.append({"char": char, "num": num})
  
    characters.sort(reverse=True, key=sort_on)
    return characters


