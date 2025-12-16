class Utils:
    @staticmethod
    def camel(snake):
        first, *other = snake.split('_')
        return ''.join([first, *map(str.title, other)])

