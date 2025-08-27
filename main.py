# Import LetterWriter class
from letter_writer import LetterWriter

# Instantiate letter_writer object
letter_writer = LetterWriter()

# Call functions from letter_class
# read.names() creates list for use in write_names("list from read names")
letter_writer.read_names()
letter_writer.write_names(letter_writer.read_names())