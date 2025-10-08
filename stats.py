def count_words(file_contents):
    words = file_contents.split();
    count = 0;
    for word in words:
        count += 1;
    print(f"Found {count} total words")
