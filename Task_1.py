from datetime import datetime

def get_days_from_today(date):
    
    """
    Обчислює кількість днів між заданою датою та поточною датою.

    Параметри:
    date (str): дата у форматі 'YYYY-MM-DD'

    Повертає:
    int: кількість днів (від’ємне число, якщо дата у майбутньому)
    """
    try:
        target_date = datetime.strptime(date, "%Y-%m-%d").date()
        current_date = datetime.today().date()
        return (current_date - target_date).days
    except ValueError:
        raise ValueError("Неправильний формат дати. Використовуйте 'YYYY-MM-DD'")



result = get_days_from_today("2021-10-09")
print("Кількість днів:", result)
