from functools import reduce
from tabulate import tabulate
from utils.utils import Utils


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

    @staticmethod
    def get_multi_kill_with_champion(games, champion):
        multiKills = {'pentaKills': 0, 'quadraKills': 0, 'tripleKills': 0, 'doubleKills': 0}
        for game in games[champion]:
            for key in multiKills:
                if game[key] > 0:
                    multiKills[key] += game[key]
        return multiKills

    @staticmethod
    def get_winrate_with_champion(games, champion):
        if games.get(champion) is None:
            return None
        wins = 0
        for game in games[champion]:
            wins += game['win']
        return Utils.get_winrate_with_total(wins, len(games[champion]))

    @staticmethod
    def get_kda_with_champion(games, champion):
        if games.get(champion) is None:
            return None
        [kills, deaths, assists] = Participant.get_kda(games[champion])
        if deaths == 0:
            return 'Perfect'
        return Utils.format_float((kills + assists) / deaths)

    @staticmethod
    def get_time_played_with_champion(games, champion):
        if games.get(champion) is None:
            return 0
        return reduce(lambda acc, game: acc + game['timePlayed'], games[champion], 0)

    @staticmethod
    def get_time_dead_with_champion(games, champion):
        if games.get(champion) is None:
            return None
        return reduce(lambda acc, game: acc + game['totalTimeSpentDead'], games[champion], 0)

    @staticmethod
    def get_most_of_kda_with_champion(games, champion, what):
        if games.get(champion) is None:
            return None
        return max(games[champion], key=lambda game: game[what])

    @staticmethod
    def get_most_cs_with_champion(games, champion):
        if games.get(champion) is None:
            return None
        return max(games[champion], key=lambda game: game['totalMinionsKilled'])

    @staticmethod
    def get_most_dmg_with_champion(games, champion, dmg_type):
        if games.get(champion) is None:
            return None
        return max(map(lambda game: game[f'totalDamage{dmg_type}'], games[champion]))

    @staticmethod
    def get_time_played_with_every_champ(games):
        return dict(map(lambda champ: (champ, {
            'time': Participant.get_time_played_with_champion(games, champ),
            'games': len(games.get(champ, []))
        }), games.keys()))

    @staticmethod
    def get_time_played_in_order(time_played):
        return sorted(map(lambda x: {'champion': x, 'time': time_played[x]['time'], 'games': time_played[x]['games']}, time_played.keys()), key=lambda x: (x['games'], x['time']), reverse=True)

    @staticmethod
    def get_stats(games):
        time = Participant.get_time_played_with_every_champ(games)
        time_played = Participant.get_time_played_in_order(time)
        return map(lambda x: {
            'winrate': Participant.get_winrate_with_champion(games, x['champion']),
            'kda': Participant.get_kda_with_champion(games, x['champion']),
            'time_dead': Participant.get_time_dead_with_champion(games, x['champion']),
            'dead_percent': Utils.get_percent(Participant.get_time_dead_with_champion(games, x['champion']), x['time']),
            'multi_kill': Participant.get_multi_kill_with_champion(games, x['champion']),
            'most_kills': Participant.get_most_of_kda_with_champion(games, x['champion'], 'kills'),
            'most_deaths': Participant.get_most_of_kda_with_champion(games, x['champion'], 'deaths'),
            'cs': Participant.get_most_cs_with_champion(games, x['champion']),
            'dmg_dealt': Participant.get_most_dmg_with_champion(games, x['champion'], 'DealtToChampions'),
            'dmg_taken': Participant.get_most_dmg_with_champion(games, x['champion'], 'Taken'),
            **x
        }, time_played)

    @staticmethod
    def print_stats(stats):
        rows = []
        for stat in stats:
            rows.append([
                stat['champion'],
                Utils.print_time(Utils.get_days(stat['time'])),
                stat['games'],
                f'{stat['winrate']}%',
                stat['kda'],
                Utils.print_time(Utils.get_days(stat['time_dead'])),
                f'{Utils.format_float(stat['dead_percent'])}%',
                stat['multi_kill']['pentaKills'],
                stat['multi_kill']['quadraKills'],
                stat['multi_kill']['tripleKills'],
                stat['multi_kill']['doubleKills'],
                f'{stat['most_kills']['kills']}/{stat['most_kills']['deaths']}/{stat['most_kills']['assists']}',
                f'{stat['most_deaths']['kills']}/{stat['most_deaths']['deaths']}/{stat['most_deaths']['assists']}',
                f'{stat['cs']['totalMinionsKilled']} | {Utils.format_float(stat['cs']['totalMinionsKilled'] * 60 /stat['cs']['timePlayed'])}',
                stat['dmg_dealt'],
                stat['dmg_taken']
            ])
        headers = ['Champion', 'Time played', 'Count', 'Winrate', 'KDA', 'Time dead', 'Dead %', 'P', 'Q', 'T', 'D', 'MK', 'MD', 'CS', 'dealt', 'taken']
        align = ('left',) + tuple(map(lambda _: 'right', headers[1:]))
        print(tabulate(rows, headers=headers, colalign=align))

