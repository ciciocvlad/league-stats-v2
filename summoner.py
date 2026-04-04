from time import sleep
from itertools import batched
from functools import reduce
from match import Match
from repository import Repository
from utils.request import Request
from utils.utils import Utils
from utils.exceptions import ServerError, FunctionCallError


class Summoner:
    def __init__(self, summoner_name, by_puuid=False):
        if by_puuid:
            url = f'https://europe.api.riotgames.com/riot/account/v1/accounts/by-puuid/{summoner_name}'
        else:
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
        if kwargs.get('start_time') is None:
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
        for game in Request.get_data(games):
            self.repo.add_summoner_game(game)

    def get_played_with(self, summoner):
        games = self.repo.list_games_of_summoner()
        return list(filter(lambda game: summoner.puuid in game['metadata']['participants'], games))

    def __get_played_with(self):
        games = self.repo.list_games_of_summoner()
        counts = {}
        for game in games:
            for key in game['metadata']['participants']:
                if key != self.puuid:
                    games = counts.get(key, [])
                    counts[key] = games + [game]
        return {key: games for key, games in counts.items() if len(games) > 1}

    def get_played_with_all(self):
        data = self.__get_played_with()
        res = {}
        for key, games in data.items():
            res[key] = {'with': {True: [], False: []}, 'against': {True: [], False: []}}
            for game in games:
                me = game['metadata']['participants'].index(self.puuid)
                duo = game['metadata']['participants'].index(key)
                side = 'with' if me < 5 and duo < 5 or me >= 5 and duo >= 5 else 'against'
                res[key][side][game['info']['participants'][me]['win']].append(game)
        return res

    def get_winrates(self, data):
        return {
            key: {
                'with': 'no games' if Utils.no_games(value['with']) else f'{Utils.get_winrates(value['with'])}%',
                'against': 'no games' if Utils.no_games(value['against']) else f'{Utils.get_winrates(value['against'])}%'
            } for key, value in data.items()}

    def get_winrate(self):
        games = self.repo.list_games_of_summoner()
        wins = loses = 0
        for game in games:
            index = game['metadata']['participants'].index(self.puuid)
            if game['info']['participants'][index]['win']:
                wins += 1
            else:
                loses += 1
        return Utils.get_winrate(wins, loses)

    def get_games_data(self):
        RATE_LIMIT = 100
        not_added = self.get_games_not_added()
        iterator = batched(not_added, RATE_LIMIT)
        remained = {}
        for _ in range(len(not_added) // RATE_LIMIT + 1):
            for game_id in next(iterator):
                game = Match.get_by_id(game_id)
                if game['status'] == 200:
                    self.repo.add_game(game['data'])
                else:
                    remained[game_id] = game
            sleep(120)
        return remained

    def get_games_not_added(self):
        game_ids = self.repo.list_game_ids()
        games = self.repo.list_all_games()
        return list(filter(lambda game_id: games.get(game_id) is None, game_ids))

    def get_time_played(self):
        games = self.repo.list_games_of_summoner()
        return reduce(lambda acc, game: acc + game['info']['gameDuration'], games, 0)

    def get_longest_game(self):
        games = self.repo.list_games_of_summoner()
        return max(map(lambda game: game['info']['gameDuration'], games))

    def sort_by_champion(self):
        games = {}
        for game in self.repo.list_games_of_summoner():
            index = game['metadata']['participants'].index(self.puuid)
            champion = game['info']['participants'][index]['championName']
            if games.get(champion) is None:
                games[champion] = []
            games[champion].append(game['info']['participants'][index])
        return games

