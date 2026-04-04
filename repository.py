import json
from pathlib import Path


class Repository:
    def __init__(self, puuid):
        home = Path.home()
        Path(home / 'lol/stats').mkdir(parents=True, exist_ok=True)
        self.summoner_file = home / f'lol/stats/{puuid}.json'
        self.games_file = home / 'lol/stats/games.json'

    def __read(self, file):
        try:
            with open(file, 'r') as f:
                data = json.load(f)
                return data
        except FileNotFoundError:
                return {}
        except json.decoder.JSONDecodeError:
                return {}

    def __write(self, file, data):
        with open(file, 'w') as f:
            json.dump(data, f)

    def list_game_ids(self):
        data = self.__read(self.summoner_file)
        return data.get('data', [])

    def list_all_games(self):
        return self.__read(self.games_file)

    def list_games_of_summoner(self):
        games_ids = self.list_game_ids()
        games = self.__read(self.games_file)
        return list(map(lambda game_id: games[game_id], games_ids))

    def get_game_by_id(self, game_id):
        data = self.__read(self.games_file)
        return data.get(game_id)

    def add_game(self, game):
        game_id = game['metadata']['matchId']
        if self.get_game_by_id(game_id) is None:
            games = self.__read(self.games_file)
            games[game_id] = game
            self.__write(self.games_file, games)

    def add_summoner_game(self, game_id):
        games = self.__read(self.summoner_file)
        data = games.get('data', [])
        if game_id not in data:
            data.append(game_id)
            games['data'] = data
            self.__write(self.summoner_file, games)

