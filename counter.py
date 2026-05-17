class WordCounter:
    def read_file(self, file_path):
        try:
            with open(file_path, "r") as file:
                return file.read()
        except FileNotFoundError:
            print(f"The file {file_path} does not exist.")
            return None

    def count_words(self, text):
        words = text.split()
        return len(words)


if __name__ == "__main__":
    file_path = input("Enter the path to the text file: ")
    counter = WordCounter()
    contents = counter.read_file(file_path)

    if contents is not None:
        total_words = counter.count_words(contents)
        print(f"The file contains {total_words} words.")
