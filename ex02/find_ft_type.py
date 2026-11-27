from typing import Any
def all_thing_is_obj(object: Any) -> int:
    if (type(object)) == str:
        print(f"{object} is in the Kitchen : {type(object)} ")
    elif type(object) == tuple or type(object) == set or type(object) == list or type(object) == dict:
        print(f"{type(object).__name__} : {type(object)}")
    else:
        print("Type not found")
    return 42