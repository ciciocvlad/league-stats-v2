from utils.request import Request


class Match:
    @staticmethod
    def get_by_id(game_id):
        url = f'https://europe.api.riotgames.com/lol/match/v5/matches/{game_id}'
        return Request.make_request(url)

