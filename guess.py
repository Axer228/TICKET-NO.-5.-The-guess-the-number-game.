def guess_game(secret, attempt):
    """
    Сравнивает attempt с secret и возвращает:
    - "больше", если attempt > secret
    - "меньше", если attempt < secret
    - "угадал", если attempt == secret

    Параметры:
        secret (int): загаданное число
        attempt (int): попытка пользователя

    Возвращает:
        str: результат сравнения
    """
    if attempt > secret:
        return "больше"
    elif attempt < secret:
        return "меньше"
    else:
        return "угадал"
