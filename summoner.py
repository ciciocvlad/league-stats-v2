from time import sleep
from itertools import batched
from match import Match
from repository import Repository
from utils.request import Request
from utils.utils import Utils
from utils.exceptions import ServerError, FunctionCallError


class Summoner:
    def __init__(self, summoner_name):
        [game_name, tag_line] = summoner_name.split('#')
        url = f'https://europe.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{game_name.replace(' ', '%20')}/{tag_line}'
        response = Request.make_request(url)
        try:
            data = Request.get_data(response)
            self.puuid = data['puuid']
            self.game_name = data['gameName']
            self.tag_line = data['tagLine']
            self.repo = Repository(self.puuid)
        except ServerError as e:
            print(e)

    def __get_games(self, **kwargs):
        params = '&'.join(f'{Utils.camel(key)}={value}' for key, value in kwargs.items())
        url = f'https://europe.api.riotgames.com/lol/match/v5/matches/by-puuid/{self.puuid}/ids?{params}'
        return Request.make_request(url)

    def get_games(self, **kwargs):
        if kwargs['start_time'] is None:
            raise FunctionCallError('No start time provided')

        games = []
        response = self.__get_games(**kwargs)
        while (data := Request.get_data(response)) != []:
            games += data
            last_game = Request.get_data(Match.get_by_id(data[-1]))
            kwargs['end_time'] = last_game['info']['gameStartTimestamp'] // 1000
            response = self.__get_games(**kwargs)
        return games

    def update_repo_games(self):
        games = self.__get_games(queue=420)
        for game in games:
            self.repo.add_summoner_game(game)

    def get_games_data(self):
        RATE_LIMIT = 100
        games = self.repo.list_game_ids()
        iterator = batched(games, RATE_LIMIT)
        all_games = []
        for _ in range(0, len(games) // RATE_LIMIT + 1):
            all_games += list(map(Match.get_by_id, next(iterator)))
            sleep(120)
        return all_games
