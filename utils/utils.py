class Utils:
    @staticmethod
    def get_percent(part, whole):
        return part / whole * 100

    @staticmethod
    def format_float(number):
        return '{:.2f}'.format(number)

    @staticmethod
    def get_winrate(wins, loses):
        total = wins + loses
        return Utils.format_float(wins / total * 100)

    @staticmethod
    def get_winrate_with_total(wins, total):
        return Utils.format_float(wins / total * 100)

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
    def get_hours(seconds):
        return [seconds // 3600, seconds % 3600 // 60, seconds % 60]

    @staticmethod
    def get_days(seconds):
        days = seconds // 86400
        remain = seconds % 86400
        hours = remain // 3600
        minutes_and_seconds = remain % 3600
        minutes = minutes_and_seconds // 60
        seconds = minutes_and_seconds % 60
        return [days, hours, minutes, seconds]

    @staticmethod
    def print_time(time):
        def print_clock(time):
            return f'0{time}' if time < 10 else str(time)
        def trim(time):
            for i in range(len(time)):
                if time[i] != 0:
                    return time[i:]
        if trim(time) is None:
            return 'None'
        return ':'.join(map(print_clock, trim(time)))

    @staticmethod
    def camel(snake):
        first, *other = snake.split('_')
        return ''.join([first, *map(str.title, other)])

