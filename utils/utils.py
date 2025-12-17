class Utils:
    @staticmethod
    def get_winrate(wins, loses):
        total = wins + loses
        return '{:.2f}'.format(wins / total * 100)

    @staticmethod
    def get_winrates(games):
        wins = len(games[True])
        loses = len(games[False]) 
        return Utils.get_winrate(wins, loses)

    @staticmethod
    def no_games(games):
        return games[True] == [] and games[False] == []

    @staticmethod
    def get_minutes(seconds):
        return [seconds // 60, seconds % 60]

    @staticmethod
    def print_time(time):
        def print_clock(time):
            return f'0{time}' if time < 10 else str(time)
        [minutes, seconds] = time
        return f'{print_clock(minutes)}:{print_clock(seconds)}'

    @staticmethod
    def camel(snake):
        first, *other = snake.split('_')
        return ''.join([first, *map(str.title, other)])

