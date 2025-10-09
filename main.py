def main():
    from stats import get_book_text
    from stats import get_word_count
    from stats import get_character_count
    from stats import sort_characters
    import sys
    
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        return 
        
    source = sys.argv[1]
    text = get_book_text(source)
    num_words = get_word_count(text)
    num_characters = get_character_count(text)
    sorted_characters = sort_characters(num_characters)

    print ("============ BOOKBOT ============\n"
    f"Analyzing book found at {source}...\n"
    "----------- Word Count ----------\n"
    f"Found {num_words} total words\n"
    "--------- Character Count -------")
    for character in sorted_characters:
        if character["char"].isalpha():
            print (f'{character["char"]}: {character["num"]}')
    print ("============= END ===============")

    return 0

main()
