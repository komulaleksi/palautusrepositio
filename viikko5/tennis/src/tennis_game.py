class TennisGame:
    SCORE_NAMES = ("Love", "Fifteen", "Thirty", "Forty")

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_score = self.player1_score + 1
        else:
            self.player2_score = self.player2_score + 1

    def get_score(self):
        if self.is_tied():
            return self.tied_score()
        if self.is_endgame():
            return self.endgame_score()
        return self.normal_score()

    def is_tied(self):
        return self.player1_score == self.player2_score

    def is_endgame(self):
        return self.player1_score >= 4 or self.player2_score >= 4

    def tied_score(self):
        if self.player1_score >= 3:
            return "Deuce"
        return f"{self.SCORE_NAMES[self.player1_score]}-All"

    def normal_score(self):
        return (
            f"{self.SCORE_NAMES[self.player1_score]}-"
            f"{self.SCORE_NAMES[self.player2_score]}"
        )

    def endgame_score(self):
        difference = self.player1_score - self.player2_score

        if difference == 1:
            return f"Advantage {self.player1_name}"
        if difference == -1:
            return f"Advantage {self.player2_name}"
        if difference >= 2:
            return f"Win for {self.player1_name}"
        return f"Win for {self.player2_name}"
