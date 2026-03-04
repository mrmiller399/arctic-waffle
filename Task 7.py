import random
def dice_game():
    # Количество игроков
    n = int(input("Input the amount of players: "))
    players = []
    results = []
    # Ввод имен игроков
    for i in range(n):
        name = input("Input names of players: ")
        players.append(name)
    print("\n--- Start ---\n")
    # Цикл для бросков кубика
    for i in range(n):
        roll = random.randint(1, 6)
        results.append(roll)
        print(players[i], "выбросил:", roll)
    # Определяем максимальный результат
    max_roll = results[0]
    winner_index = 0
    for i in range(1, n):
        if results[i] > max_roll:
            max_roll = results[i]
            winner_index = i
    print("\nПобедитель:", players[winner_index], "с результатом", max_roll)
# Запуск игры
dice_game()