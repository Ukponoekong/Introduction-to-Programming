
"""
Author: Ukpono Ekong 

Practice opening files and reading text from them. Have your program open the file, read 
through it line by line, strip off leading and trailing whitespace and display each book to the screen.
""" 
with open("books.txt") as book_file:

    for data in book_file:
        data_item = data.strip()
        print(data_item)
