from fastapi import FastAPI




#1
# mkdir hello-api
# cd hello-api
# python -m venv .venv
# .venv\Scripts\Activate.ps1
# pip install "fastapi[standard]"
# pip list


#2
# app = FastAPI()
#
#
# @app.get("/")
# def home():
#     return {"message": "Hello from my first server!"}


#3
# שליחץ get
# השרת מקבל בפורט 8000
# מציאת הroute המתאים
# מחזירה dict
# המרה לjson והחזרת 200



app = FastAPI(title="Quotes API")

qu = [
    {"text": "fdcvf.", "author": "kkkkk"},
    {"text": "x", "author": "qqqqqq"},
    {"text": "edd;d;", "author": "llllll"},
]


@app.get("/quotes")
def all_quotes():
    return qu


@app.get("/quotes/count")
def count_quotes():
    return {"count": len(qu)}



# כל המתודות והראוטים שבנינו
# toute, tryit נונים את הנתונים רואים את הבקשה ואת התשובה והקוד