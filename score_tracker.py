class ScoreTracker:
    def __init__(self, player_score):
        self.player_score = player_score
        self.file_location = "..\\..\\OneDrive - Parsons FED\\Desktop\\high_score.txt"

    def new_high_score(self):
        with open(self.file_location) as file:
            high_score = file.read()
        if self.player_score > int(high_score):
            with open(self.file_location, "w") as file:
                file.write(str(self.player_score))
        with open(self.file_location) as file:
            high_score = file.read()
            print(high_score)