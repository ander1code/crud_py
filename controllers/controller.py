import sqlite3
from sqlite3 import Cursor
from services.connection import ConnectionFactory
from models.models import NaturalPerson, LegalPerson
from datetime import datetime

class Controller(object):
    
    def __init__(self, np: NaturalPerson=None, lp: LegalPerson=None):
        self.__np = np
        self.__lp = lp
        self.__conn = ConnectionFactory().get_connection() if self.__np != None or self.__lp != None else None
    
    def __insert_person(self) -> int: 
        try:
            cursor: Cursor  = self.__conn.cursor()
            cursor.execute(
                'INSERT INTO PERSON (NAME, EMAIL, STATUS) VALUES (?, ?, ?)', 
                (self.__np.name, self.__np.email, 'A' if self.__np.status else 'I',)
            )
            return cursor.lastrowid
        except sqlite3.Error as error:
            print(f'Error: {error}')
            self.__conn.rollback()
            return False
    
    def __insert_natural_person(self, person_id) -> int: 
        try:
            cursor: Cursor  = self.__conn.cursor()
            cursor.execute('INSERT INTO NATURAL_PERSON (PERSON_ID, CPF, SALARY, BIRTHDAY, GENDER) VALUES (?, ?, ?, ?, ?)', 
                (
                    person_id, 
                    self.__np.cpf, 
                    self.__np.salary, 
                    datetime.strftime(self.__np.birthday, '%Y-%m-%d'),
                    self.__np.gender
                ,)
            )
            return True
        except sqlite3.Error as error:
            print(f'Error: {error}')
            self.__conn.rollback()
            return False

    def insert_natural_person(self) -> bool: 
        try:
            if self.__conn is None:
                raise ValueError('No connection!')
            person_id = self.__insert_person()
            if not person_id is None:
                if self.__insert_natural_person(person_id):
                    self.__conn.commit()
                    return True
            return False
        finally:
            ConnectionFactory().close_connection()
            
    def __update_person(self) -> bool: 
        try:
            cursor: Cursor  = self.__conn.cursor()
            cursor.execute(
                'UPDATE PERSON SET NAME = ?, STATUS = ? WHERE ID = ?', 
                (self.__np.name, 'A' if self.__np.status else 'I', self.__np.id)
            )
            return True
        except sqlite3.Error as error:
            print(f'Error: {error}')
            self.__conn.rollback()
            return False
    
    def __update_natural_person(self) -> bool: 
        try:
            cursor: Cursor  = self.__conn.cursor()
            cursor.execute('UPDATE NATURAL_PERSON SET SALARY = ?, BIRTHDAY = ?, GENDER = ? WHERE ID = ?', 
                (
                    self.__np.salary, 
                    self.__np.birthday,
                    self.__np.gender,
                    self.__np.id
                ,)
            )
            return True
        except sqlite3.Error as error:
            print(f'Error: {error}')
            self.__conn.rollback()
            return False

    def update_natural_person(self) -> bool: 
        try:
            if self.__conn is None:
                raise ValueError('No connection!')
            result = self.__update_person()
            if result:
                if self.__update_natural_person():
                    self.__conn.commit()
                    return True
            return False
        finally:
            ConnectionFactory().close_connection()
            
    def __delete_person(self) -> int: 
        try:
            cursor: Cursor  = self.__conn.cursor()
            cursor.execute(
                'DELETE FROM PERSON WHERE ID = ?', 
                (self.__np.id,)
            )
            return True
        except sqlite3.Error as error:
            print(f'Error: {error}')
            self.__conn.rollback()
            return False
    
    def __delete_natural_person(self) -> int: 
        try:
            cursor: Cursor  = self.__conn.cursor()
            cursor.execute(
                'DELETE FROM NATURAL_PERSON WHERE ID = ?', 
                (self.__np.id,)
            )
            return True
        except sqlite3.Error as error:
            print(f'Error: {error}')
            self.__conn.rollback()
            return False

    def delete_natural_person(self) -> bool: 
        try:
            if self.__conn is None:
                raise ValueError('No connection!')
            person_id = self.__delete_natural_person()
            if not person_id is None:
                if self.__delete_person():
                    self.__conn.commit()
                    return True
            return False
        finally:
            ConnectionFactory().close_connection()
    
    def get_natural_person_by_cpf(self) -> NaturalPerson | None:
        try:
            cursor: Cursor = self.__conn.cursor()
            cursor.execute("""
                SELECT
                    PERSON.ID AS ID,
                    PERSON.NAME AS NAME,
                    PERSON.EMAIL AS EMAIL,
                    PERSON.STATUS AS STATUS,
                    NATURAL_PERSON.CPF AS CPF,
                    NATURAL_PERSON.SALARY AS SALARY,
                    NATURAL_PERSON.BIRTHDAY AS BIRTHDAY,
                    NATURAL_PERSON.GENDER AS GENDER
                FROM PERSON
                INNER JOIN NATURAL_PERSON
                    ON PERSON.ID = NATURAL_PERSON.PERSON_ID
                WHERE NATURAL_PERSON.CPF = ?
            """, (self.__np.cpf,))

            natural_person = cursor.fetchone()
            
            if natural_person is None:
                return None
            
            np = NaturalPerson(
                id=natural_person[0],
                name=natural_person[1],
                email=natural_person[2],
                status= True if natural_person[3] == 'A' else False,
                cpf=natural_person[4],
                salary=natural_person[5],
                birthday=natural_person[6],
                gender=natural_person[7]
            )
            return np
        except sqlite3.Error as error:
            print(f'Database error: {error}')
            return None
        finally:
            if self.__conn is not None:
                ConnectionFactory().close_connection()
                self.__conn = None
                
    def get_natural_person_by_name(self) -> NaturalPerson | None:
        try:
            cursor: Cursor = self.__conn.cursor()
            cursor.execute("""
                SELECT
                    PERSON.ID AS ID,
                    PERSON.NAME AS NAME,
                    PERSON.EMAIL AS EMAIL,
                    PERSON.STATUS AS STATUS,
                    NATURAL_PERSON.CPF AS CPF,
                    NATURAL_PERSON.SALARY AS SALARY,
                    NATURAL_PERSON.BIRTHDAY AS BIRTHDAY,
                    NATURAL_PERSON.GENDER AS GENDER
                FROM PERSON
                INNER JOIN NATURAL_PERSON
                    ON PERSON.ID = NATURAL_PERSON.PERSON_ID
                WHERE PERSON.NAME LIKE ?
            """, (f"{self.__np.name}%",))

            natural_people = cursor.fetchall()
            
            if natural_people is None:
                return None
            
            natural_people_result = []
            
            for natural_person in natural_people:
                np = NaturalPerson(
                    id=natural_person[0],
                    name=natural_person[1],
                    email=natural_person[2],
                    status= True if natural_person[3] == 'A' else False,
                    cpf=natural_person[4],
                    salary=natural_person[5],
                    birthday=natural_person[6],
                    gender=natural_person[7]
                )
                natural_people_result.append(np)
            return natural_people_result
        except sqlite3.Error as error:
            print(f'Database error: {error}')
            return []
        finally:
            if self.__conn is not None:
                ConnectionFactory().close_connection()
                self.__conn = None