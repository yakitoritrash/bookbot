def count_words(file_contents):
    words = file_contents.split();
    count = 0;
    for word in words:
        count += 1;
    print(f"Found {count} total words")

def char_count(file_contents):
    words = file_contents.lower().split();
    ret = {"a":0, "b":0, "c":0, "d":0, "e":0, "f":0, "g":0, "h":0, "i":0, "j":0, "k":0, "l":0, "m":0, "n":0, "o":0, "p":0, "q":0, "r":0, "s":0, "t":0, "u":0, "v":0, "w":0, "x":0, "y":0, "z":0, "æ": 0, "â": 0, "ê": 0, "ë": 0, "ô": 0};
    keys = list(ret.keys())
    for word in words:
        char = list(word)
        for c in char:
            for key in keys:
                if c == key:
                    ret[c] += 1;
    return (ret);

def sort_on(items):
    return items["num"]

def format_dict(ret):
    ret_dict = [];
    ret_keys = list(ret.keys());
    ret_val = list(ret.values());
    dict = {};
    for i in range(0, len(ret)):
        dict = {"name": ret_keys[i], "num": ret_val[i]}
        ret_dict.append(dict);
    ret_dict.sort(reverse=True, key=sort_on);
    for i in range(0, len(ret_dict)):
        print(f"{ret_dict[i].get('name')}: {ret_dict[i].get('num')}")
