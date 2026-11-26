from models.models import NaturalPerson
from controllers.controller import Controller
from datetime import date
from .validations import Validations

class Crud:
    _instance = None

    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def show_errors(self, errors):
        print('ERROR LIST:')
        for error in errors:
            print(f" - {error}")
        
    def insert_natural_person(
            self, 
            name: str, 
            email: str, 
            status: bool, 
            cpf: str, 
            salary: float, 
            birthday: date, 
            gender: str
        ):
        
        np = NaturalPerson(
            name=name,
            email=email,
            status=status,
            cpf=cpf,
            salary=salary,
            birthday=birthday,
            gender=gender,
        )
        
        validation = Validations()
        if(validation.natural_person_validation(np, None) == True):
            result =  Controller(np).insert_natural_person()
            return result
        self.show_errors(validation.errors)
    
    def update_natural_person(
            self, 
            name: str, 
            email: str, 
            status: bool, 
            cpf: str, 
            salary: float, 
            birthday: date, 
            gender: str
        ):
    
        np = NaturalPerson(
            name=name,
            email=email,
            status=status,
            cpf=cpf,
            salary=salary,
            birthday=birthday,
            gender=gender,
        )
        
        validation = Validations()
        instance = self.get_natural_person_by_cpf(cpf=cpf)
        if instance is None:
            return False
        
        if(validation.natural_person_validation(np, instance) == True):
            np.id = instance.id
            result =  Controller(np).update_natural_person()
            return result
        self.show_errors(validation.errors)

    def get_natural_person_by_cpf(self, cpf):
        np = NaturalPerson()
        np.cpf = cpf
        natural_person = Controller(np).get_natural_person_by_cpf()
        return natural_person
    
    def get_natural_person_by_name(self, name):
        np = NaturalPerson()
        np.name = name
        natural_people = Controller(np).get_natural_person_by_name()
        return natural_people
    
    def delete_natural_person(self, cpf):
        np = NaturalPerson()
        np.cpf = cpf
        natural_person = Controller(np).get_natural_person_by_cpf()
        if not natural_person is None:
            result = Controller(natural_person).delete_natural_person()
            return result
        return False
     