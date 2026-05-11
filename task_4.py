class EmployeeSalary:
    hourly_payment = 400
    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours is None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, hourly_payment):
        cls.hourly_payment = hourly_payment

    def salary(self):
        return self.hours * self.hourly_payment
    

anton = EmployeeSalary('Anton', 40, 2, 'Anton@email.com')
print(anton.salary())

ivan = EmployeeSalary.get_hours('Ivan', None, 2, 'Ivan@email.com')
print(ivan.hours)

olga = EmployeeSalary.get_email('Olga', 35, 2, None)
print(olga.email)

EmployeeSalary.set_hourly_payment(450)
print(anton.salary())