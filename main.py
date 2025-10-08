from stats import count_words
from stats import char_count 
from stats import format_dict 
import sys
def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read();
        return (file_contents);

def main():
    if len(sys.argv) == 1:
        print("Usage: python3 main.py <path_to_book>");
        sys.exit(1);
    print("============ BOOKBOT ============");
    print(f"Analyzing book found at {sys.argv[1]}...");
    print("----------- Word Count ----------");
    content = get_book_text(sys.argv[1])
    count_words(content);
    print("----------- Character Count ----------");
    ret = char_count(content);
    format_dict(ret)

    print("============ END ============");
main();
