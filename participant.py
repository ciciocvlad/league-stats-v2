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
        pings = {
            'allInPings': 0,
            'assistMePings': 0,
            'basicPings': 0,
            'commandPings': 0,
            'dangerPings': 0,
            'enemyMissingPings': 0,
            'enemyVisionPings': 0,
            'getBackPings': 0,
            'holdPings': 0,
            'needVisionPings': 0,
            'onMyWayPings': 0,
            'pushPings': 0,
            'retreatPings': 0,
            'visionClearedPings': 0
        }
        for game in games:
            for ping in pings.keys():
                pings[ping] += game[ping]
        return pings

    @staticmethod
    def get_damage_dealt(games):
        damage = {
            'damageDealtToBuildings': 0,
            'damageDealtToEpicMonsters': 0,
            'damageDealtToObjectives': 0,
            'damageDealtToTurrets': 0,
            'magicDamangeDealt': 0,
            'magicDamageDealtToChampions': 0,
            'physicalDamageDealt': 0,
            'physicalDamageDealtToChampions': 0,
            'totalDamageDealt': 0,
            'totalDamageDealtToChampions': 0,
            'trueDamageDealt': 0,
            'trueDamageDealtToChampions': 0
        }
        for game in games:
            for key in damage.keys():
                damage[key] += game[key]
        return damage

    @staticmethod
    def get_multi_kill(games):
        multiKills = {'pentaKills': [], 'quadraKills': []}
        for champ in games:
            for game in games[champ]:
                for key in multiKills:
                    if game[key] > 0:
                        multiKills[key].append(game)
        return multiKills

