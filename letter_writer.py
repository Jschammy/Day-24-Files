class LetterWriter:
    """Letter Writer Class to store file paths to project specific files."""
    def __init__(self):
        self.starting_letter = "./Mail Merge Project Start\\Input\\Letters\\starting_letter.txt"
        self.invited_names = "./Mail Merge Project Start\\Input\\Names\\invited_names.txt"
        self.ready_to_send = "./Mail Merge Project Start\\Output\\ReadyToSend"

    def read_names(self):
        """Opens name file, reads each name, returns names_list."""
        with open(self.invited_names, "r") as invited_names:
            names_str = invited_names.read()
            names_list = []
            for name in names_str.splitlines():
                names_list.append(name)
            return names_list

    def write_names(self, names_list):
        """Writes each name from the names_list to a new file in a different directory."""
        for name in names_list:
            with open(self.starting_letter, "r") as starting_letter:
                content = starting_letter.read()
                ready_letter = content.replace("[name]", f"{name}")
                with open(f"{self.ready_to_send}\\{name}.txt", "w") as file_to_send:
                    file_to_send.write(ready_letter)