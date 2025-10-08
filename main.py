from stats import count_words
def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read();
        return (file_contents);

def main():
    content = get_book_text("books/frankenstein.txt")
    count_words(content);

main();
