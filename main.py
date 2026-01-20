def get_book_text(file):
    with open(file) as f:
        file_contents = f.read()
        #print(file_contents)
        return file_contents

def get_num_words(contents):
    num_words = []
    num_words = contents.split()
    print("Found",len(num_words),"total words")


def main():
    contents = get_book_text("./books/frankenstein.txt")
    get_num_words(contents)

main()