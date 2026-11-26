from abc import ABC, abstractmethod
from datetime import date

class Person(ABC):

    def __init__(
            self, 
            id: int = 0, 
            name: str = '', 
            email: str = '', 
            status: bool = True,
        ):
        self._id = id
        self._name = name
        self._email = email
        self._status = status
        
    @property
    def id(self) -> int:
        return self._id
    
    @id.setter
    def id(self, id: int) -> None:
        self._id = id        
    
    @property
    def name(self) -> str:
        return self._name
    
    @name.setter
    def name(self, name: str) -> None:
        self._name = name    
    
    @property  
    def email(self) -> str:
        return self._email
    
    @email.setter
    def email(self, email: str) -> None:
        self._email = email    
    
    @property
    def status(self) -> bool:
        return self._status
    
    @status.setter
    def status(self, status: bool) -> None:
        self._status = status    
        
    @abstractmethod
    def __str__(self) -> str:
        return (
            f"ID: {self.id}, "
            f"Name: {self.name}, " 
            f"E-mail: {self.email}, "
            f"Status: {self.status} "
        )
    
class NaturalPerson(Person):
    
    def __init__(
            self, 
            id: int = 0, 
            name: str = '', 
            email: str = '', 
            status: bool = True, 
            cpf: str = '', 
            salary: float = 0.00, 
            birthday: date = None, 
            gender: str = '',
        ):
        super().__init__(id, name, email, status)
        self.__cpf = cpf
        self.__salary = salary
        self.__birthday = birthday
        self.__gender = gender
        
    @property
    def cpf(self) -> str:
        return self.__cpf
    
    @cpf.setter
    def cpf(self, cpf: str) -> None:
        self.__cpf = cpf     
        
    @property
    def salary(self) -> float:
        return self.__salary
    
    @salary.setter
    def salary(self, salary: float) -> None:
        self.__salary = salary    
        
    @property
    def birthday(self) -> date:
        return self.__birthday
    
    @birthday.setter
    def birthday(self, birthday: date) -> None:
        self.__birthday = birthday     
        
    @property
    def gender(self) -> str:
        return self.__gender
    
    @gender.setter
    def gender(self, gender: str) -> None:
        self.__gender = gender    
        
    def __str__(self) -> str:
        return (
            f"{super().__str__()}, " 
            f"CPF: {self.cpf}, " 
            f"Salary: {self.salary}, "
            f"Gender: {self.gender} "
        )    


class LegalPerson(Person):
    
    def __init__(
            self, 
            id: int, 
            name: str, 
            email: str, 
            status: bool, 
            cnpj: str
        ):
        super().__init__(id, name, email, status)
        self.__cnpj = cnpj
        
    @property
    def cnpj(self):
        return self.__cnpj
    
    @cnpj.setter
    def cnpj(self, cnpj: str):
        self.__cnpj = cnpj   
        
    def __str__(self):
        return f"{super().__str__()}, CNPJ: {self.cnpj}"          
