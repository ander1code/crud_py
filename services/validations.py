from enum import Enum
from datetime import date
from .connection import ConnectionFactory

class Validations(object):
    
    # -------------------------------------------------------------------------------------------------

    def __init__(self):
        self.errors = []
    # -------------------------------------------------------------------------------------------------

    class __REGEX(Enum):
        EMAIL = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        CPF = r'\d{11}'
        CNPJ = r'\d{14}'
        
    def __value_validation(self, variable_name, variable):
        if variable is None:
            self.errors.append(f'{variable_name} is empty.')
            return
        
    def __string_validation(self, variable_name, variable, min_length, max_length):
        if variable is None:
            self.errors.append(f'{variable_name} is empty.')
            return
        variable = variable.strip()
        if not ((len(variable) >= min_length) and (len(variable) <= max_length)):
            self.errors.append(f'Invalid {variable_name}.')
            return
        return variable

    def __regex_validation(self, variable_name, variable, regex):
        import re
        if not re.fullmatch(pattern=regex.value, string=variable):
            self.errors.append(f'Invalid {variable_name}.')
            return 
        
    def __number_validation(self, variable_name, variable, min_value, max_value):
        if min_value >= max_value:
            raise ValueError('Invalid interval number')
        if not ((variable >= min_value) and (variable <= max_value)):
            self.errors.append(f'Invalid {variable_name}.')

    # -------------------------------------------------------------------------------------------------

    def __name_validation(self, name):
        name = self.__string_validation('name', name, 5, 50)
        return name
        
    def __email_validation(self, email, instance=None):
        email = self.__string_validation("e-mail", email, 6, 50)
        self.__regex_validation('e-mail', email, self.__REGEX.EMAIL)
        # DATABASE VALIDATION
        cursor = ConnectionFactory().get_connection().cursor()
        if instance:
            cursor.execute('SELECT * FROM PERSON WHERE id != ? AND email = ?', (instance.id, email, ))
        else:
            cursor.execute('SELECT * FROM PERSON WHERE email = ?', (email, ))
        person = cursor.fetchone()
        cursor.close()
        ConnectionFactory().close_connection()
        if person:
            self.errors.append('E-mail already is registered.')
            return
        
    def __status_validation(self, status):
        self.__value_validation('status', status) 
        
    # -------------------------------------------------------------------------------------------------

    def __cpf_validation(self, cpf, instance=None):
        cpf = self.__string_validation('CPF', cpf, 11, 11)
        self.__regex_validation('CPF', cpf, self.__REGEX.CPF)
        # DATABASE VALIDATION
        cursor = ConnectionFactory().get_connection().cursor()
        if instance:
            cursor.execute('SELECT * FROM NATURAL_PERSON WHERE id != ? AND cpf = ?', (instance.id, cpf, ))
        else:
            cursor.execute('SELECT * FROM NATURAL_PERSON WHERE cpf = ?', (cpf, ))
        natural_person = cursor.fetchone()
        cursor.close()
        ConnectionFactory().close_connection()
        if natural_person:
            self.errors.append('CPF already is registered.')
            return
        
    def __salary_validation(self, salary):
        self.__value_validation('salary', salary)
        self.__number_validation('salary', salary, 0.00, 9999999999.99)

    def __birthday_validation(self, birthday):
        self.__value_validation('birthday', birthday)
        """
        try:
            print('validanbdo formato...')
            date.fromisoformat(birthday.strip())
        except:
            self.errors.append(f'Invalid birthday.')
            return
        """
        today = date.today()
        min_birthday = None
        max_birthday = None
        try:
            min_birthday = date(today.year - 130, today.month, today.day)
        except:
            min_birthday = date(today.year - 130, today.month, 28)
            
        try:
            max_birthday = date(today.year - 18, today.month, today.day)
        except:
            max_birthday = date(today.year - 18, today.month, 28)
        
        if not ((birthday >= min_birthday) and (birthday <= max_birthday)):
            self.errors.append(f'Invalid birthday.')
            return

    def __gender_validation(self, gender):
        gender = self.__string_validation('gender', gender, 1, 1)
        if not gender in ['M','F','O']:
            self.__errors.append(f'Invalid gender.')

    # -------------------------------------------------------------------------------------------------
        
    def __cnpj_validation(self, cnpj, instance=None):
        cnpj = self.__string_validation('CNPJ', cnpj, 14, 14)
        self.__regex_validation('CNPJ', cnpj, self.__REGEX.CNPJ)
        # DATABASE VALIDATION
        cursor = ConnectionFactory().get_connection().cursor()
        if instance:
            cursor.execute('SELECT * FROM LEGAL_PERSON WHERE id != ? AND cnpj = ?', (instance.id, cnpj, ))
        else:
            cursor.execute('SELECT * FROM LEGAL_PERSON WHERE cnpj = ?', (cnpj, ))
        legal_person = cursor.fetchone()
        cursor.close()
        ConnectionFactory().close_connection()
        if legal_person:
            self.errors.append('CNPJ already is registered.')
            return
        
    # -------------------------------------------------------------------------------------------------

    def __person_validation(self, person, instance=None):
        self.__name_validation(person.name)
        self.__email_validation(person.email, instance)
        self.__status_validation(person.status)
        
    def natural_person_validation(self, natural_person, instance=None):
        self.errors.clear()
        self.__person_validation(natural_person, instance)
        self.__cpf_validation(natural_person.cpf, instance)
        self.__salary_validation(natural_person.salary)
        self.__birthday_validation(natural_person.birthday)
        self.__gender_validation(natural_person.gender)
        return True if len(self.errors) == 0 else False
    
    def legal_person_validation(self, legal_person, instance=None):
        self.errors.clear()
        self.__person_validation(legal_person, instance)
        self.__cnpj_validation(legal_person.cnpj, instance)
        return True if len(self.errors) == 0 else False
    
    
        
        
        


