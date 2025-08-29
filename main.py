from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import re
app=FastAPI()
class InputModel(BaseModel):
    data:List[str]
@app.post("/bfhl")
def bfhl(input_data:InputModel):
    arr=input_data.data
    even=[]
    odd=[]
    alpha=[]
    special=[]
    total=0
    concat=[]
    regex=re.compile(r'^[+-]?\d+$')
    for s in arr:
        if regex.fullmatch(s):
            n=int(s)
            total+=n
            if n%2==0:
                even.append(str(n))
            else:
                odd.append(str(n))
            
        elif s.isalpha():
            alpha.append(s.upper())
            concat.extend(list(s))
        else:
            special.append(s)
            for ch in s:
                if ch.isalpha():
                    concat.append(ch)
    reversed_concat=concat[::-1]
    l=[]
    for i ,ch in enumerate(reversed_concat):
        l.append(ch.upper() if i%2==0 else ch.lower())
    string=''.join(l)
    return{
        "is_success": True,
        "user_id": "john_doe_17091999",
        "email": "john@xyz.com",
        "roll_number": "ABCD123",
        "odd_numbers": odd,
        "even_numbers": even,
        "alphabets": alpha,
        "special_characters": special,
        "sum": str(total),
        "concat_string": string
    }
