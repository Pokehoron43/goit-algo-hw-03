from random import randint
def get_numbers_ticket(min, max, quantity):

    """
    Генерує список унікальних випадкових чисел для лотерейного квитка.

    Параметри:
    min (int): мінімальне можливе число (>= 1)
    max (int): максимальне можливе число (<= 1000)
    quantity (int): кількість чисел для генерації

    Повертає:
    lottery_numbers_list (list): відсортований список унікальних чисел або порожній список при некоректних параметрах
    """
    if min < 1 or max > 1000 or min >= max:
        return []
    if quantity < 1 or quantity > (max - min + 1):
        return []
    
    lottery_numbers_list=[]
    for _ in range(quantity):
        random_num = randint(min, max)
        while random_num in lottery_numbers_list:
            random_num = randint(min, max)

        lottery_numbers_list.append(random_num)

    lottery_numbers_list.sort()
    return lottery_numbers_list

lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)
