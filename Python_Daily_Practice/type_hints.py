# ****************************************************************************
# Source : https://towardsdatascience.com/type-hints-in-python-1c096f44f375/
# ****************************************************************************

# Convert the below to type hint
print("1. First Overview")
# def meet_someone(name, age):
#     return f"Hey {name}, I heard you are {age}. I'm 21 and from Mars!"

print('''
=============
def meet_someone(name : str, age: int) -> str :
    return f"Hey {name}, I heard you are {age}. I'm 21 and from Mars!"
=============
''')

print("2. Multiple Data Types")

from typing import Union

print('''
==================
def person_data(name : str, age : Union[int, float]) -> str :
    return f"Hey {name}, I heard you are {age}. I'm 21 and from Mars!"
==================
''')

print("3. Advanced Data Types")

print('''
==================
def meet_them_all(people : dict[str, int | float]) -> str :
    msg = ''
    for person in people:
        msg += meet_someone(person, people[person])
    return msg
==================
''')

print("4. The Optional Operator")

print('''
==================
from typing import Optional
      
def meet_somebody(first_name : str, age : int | float, last_name : None | str = None) -> str :
    return f"Hey {first_name}{' ' + last_name if last_name else ''}, "f"I heard you are {age}. I'm 21 and from Mars!"

def meet_somebody(first_name : str, age : int | float, last_name : Optional[str] = None) -> str :
    return f"Hey {first_name}{' ' + last_name if last_name else ''}, "f"I heard you are {age}. I'm 21 and from Mars!"
==================
''')


