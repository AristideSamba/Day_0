from typing import Any
def all_thing_is_obj(object: Any) -> int:
    if (type(object)) == str:
        print(f"{object} is in the Kitchen : {type(object)} ")
    elif type(list) is None:
        print("Type not found")
    else:
        print(f"{type(object).__name__} : {type(object)}")
    return 42