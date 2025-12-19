from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

if __name__ == '__main__':
    current_date = datetime.now().strftime("%Y-%m-%d")
    print("Текущая дата:", current_date)

    employees = get_employees()
    print("Сотрудники:", employees)

    salary_info = calculate_salary()
    print("Информация о зарплате:", salary_info)