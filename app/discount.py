import os

def final_price(amount: int) -> int:
    """ Расчет итоговой суммы заказа с учетом скидки."""
    
    if amount <= 0:
        raise ValueError("Сумма должна быть положительной")

    if amount >= 5000:
        return amount * 95 // 100

    return amount