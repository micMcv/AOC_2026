import re
import collections

def get_list_of_items(data  , mode="int_list"):
    if mode == "int_list":
        return list(map(int, re.findall(r"[0-9]+" , data)))
    if mode == "string_list":
        return list(map(int, re.findall(r"[a-zA-Z]+" , data)))

