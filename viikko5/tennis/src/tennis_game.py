class TennisGame:
    _LOVE_SCORE = 0
    _FIFTEEN_SCORE = 1
    _THIRTY_SCORE = 2
    _FORTY_SCORE = 3
    _POINTS_TO_WIN = 4
    _ADVANTAGE_LEAD = 1

    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_score = 0
        self.player2_score = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_score += 1
        else:
            self.player2_score += 1

    def get_score(self):
        if self.player1_score == self.player2_score:
            return self._get_tied_score()

        if self._has_reached_win_point():
            return self._get_advantage_or_winner()

        return self._get_regular_score()

    def _get_tied_score(self):
        if self.player1_score >= self._FORTY_SCORE:
            return "Deuce"

        return f"{self._get_point_name(self.player1_score)}-All"

    def _has_reached_win_point(self):
        return (
            self.player1_score >= self._POINTS_TO_WIN
            or self.player2_score >= self._POINTS_TO_WIN
        )

    def _get_advantage_or_winner(self):
        score_difference = self.player1_score - self.player2_score

        if score_difference == self._ADVANTAGE_LEAD:
            return "Advantage player1"

        if score_difference == -self._ADVANTAGE_LEAD:
            return "Advantage player2"

        if score_difference > 0:
            return "Win for player1"

        return "Win for player2"

    def _get_regular_score(self):
        player1_points = self._get_point_name(self.player1_score)
        player2_points = self._get_point_name(self.player2_score)
        return f"{player1_points}-{player2_points}"

    def _get_point_name(self, score):
        if score == self._LOVE_SCORE:
            return "Love"
        if score == self._FIFTEEN_SCORE:
            return "Fifteen"
        if score == self._THIRTY_SCORE:
            return "Thirty"
        return "Forty"
