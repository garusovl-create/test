# level.py
from db.database import get_user_level, update_level, add_xp

def get_user_level_safe(user_id: int) -> str:
    """
    Получаем уровень пользователя. Если пользователя нет в базе — возвращаем A1.
    """
    level = get_user_level(user_id)
    if not level:
        return "A1"
    return level

def level_up(user_id: int, xp_amount: int = 50) -> str:
    """
    Добавляем XP пользователю и обновляем уровень.
    Возвращаем новый уровень.
    """
    # добавляем XP
    add_xp(user_id, xp_amount)
    # обновляем уровень в зависимости от XP
    update_level(user_id)
    # возвращаем текущий уровень
    return get_user_level_safe(user_id)
