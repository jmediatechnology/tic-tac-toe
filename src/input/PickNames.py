from src.output.Prints import warning
from third_party.spronck.pcinput import getString


def pick_names() -> tuple[str, str]:
    hero_name: str = getString('Write hero name: ').capitalize()
    hero_name = 'Hero' if hero_name == '' else hero_name

    enemy_name: str = getString('Write enemy name: ').capitalize()
    enemy_name = 'Computer' if enemy_name == '' else enemy_name

    while hero_name == enemy_name:
        warning(f'Name {enemy_name} is taken, pick a different enemy name.')
        enemy_name: str = getString('Write enemy name: ').capitalize()

    return hero_name, enemy_name
