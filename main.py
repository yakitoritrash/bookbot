from stats import count_words
from stats import char_count 
from stats import format_dict 
def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read();
        return (file_contents);

def main():
    print("============ BOOKBOT ============");
    print("Analyzing book found at books/frankenstein.txt...");
    print("----------- Word Count ----------");
    content = get_book_text("books/frankenstein.txt")
    count_words(content);
    print("----------- Character Count ----------");
    ret = char_count(content);
    format_dict(ret)

    print("============ END ============");
main();
