class Participant:
    @staticmethod
    def get_time_spent_dead(game, champion):
        index = list(map(lambda x: x['championName'], game['info']['participants'])).index(champion)
        dead = game['info']['participants'][index]['totalTimeSpentDead']
        return [dead // 60, dead % 60]

    @staticmethod
    def get_kda(games):
        kills = deaths = assists = 0
        for game in games:
            kills += game['kills']
            deaths += game['deaths']
            assists += game['assists']
        return [kills, deaths, assists]

    @staticmethod
    def get_death_timer(games):
        death = 0
        for game in games:
            death += game['totalTimeSpentDead']
        return death

    @staticmethod
    def get_pings(games):
        pings = [0, 0, 0, 0]
