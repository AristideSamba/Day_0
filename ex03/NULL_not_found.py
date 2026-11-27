
from typing import Any
def NULL_not_found(object: Any) -> int:
    if object is None:
        print (f"Nothing : {None} {type(object)} ")
    elif type(object) == float and str(object) =='nan' :
        print(f"Cheese : nan {type(object)} ")
    elif type(object) == int and object == 0:
        print(f"Zero: 0 {type(object)}")
    elif type(object) == str and object =="":
        print(f"Empty: {type(object)}")
    elif type(object) == bool and object is False:
        print(f"Fake: False {type(object)}")
    else :
        print(f"Type not found")
        return 1
    return 0