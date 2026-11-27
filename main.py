from fastapi import FastAPI
import random
import time

gen=FastAPI()
store_otp=None
generate_time=None
def four_otp():
    return random.randint(1000,9999)

def six_otp():
    return random.randint(100000,999999)

def eight_otp():
    return random.randint(10000000,99999999)

@gen.get('/generate-otp')
def gen_otp(digits:int=6):

    global store_otp,generate_time

    if digits==4:
        store_otp=four_otp()

    elif digits==6:
        store_otp=six_otp()

    elif digits==8:
        store_otp=eight_otp()

    else:
        return {"message": "selects from only 4,6,or 8"}

    generate_time=time.time()

    return{
        "otp":store_otp,
        "message":"succesfully generate otp",
        "expires":"otp expires in a 30sec"
    }
@gen.get('/verify-otp')
def verifying(otp:int):
    global store_otp,generate_time

    if store_otp==None:
        return{"message":"generate otp first"}

    cur_time=time.time()

    closed_time=cur_time-generate_time

    if closed_time>30:

        store_otp=None
        generate_time=None

        return{"message":"otp expired ,generate new otp"}
    if store_otp==otp:

        store_otp=None
        generate_time=None

        return{"message":"valid"}
    else:
        return{"message":"invalid"}
    


    




