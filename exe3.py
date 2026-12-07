

#1

# Path Parameter:
# מזהה סטודנט
#
# Query Parameter:
# סינון לפי עיר
# מספר תוצאותלהחזרה
#
# body:
# שם וגיל שך סטודנט חדש
# נתונים מעודכנים של סטודנט קיים



#2
# https://api.kodkod.dev/students/7/grades?semester=2&limit=5
# path: https://api.kodkod.dev/students
# מזהה: /7/grades
# query: ?semester=2&limit=5


#3
# https://api.x.com/students?city=haifa
# https://api.x.com/students?city=haifa&limit=10
# https://api.x.com/students/7
# https://api.x.com/students/7/grades?semester=1


#4
# path: /students/7
# query: ?notify=true
# body: {"name": "Dana Cohen", "age": 25}


#5
# GET /students?id=7
# אמור להיות param חלק מהנתיב /students/id=7
#
# GET /students/city/Haifa
# אמור להיות  query   /students?city=haifa
#
# GET /login?user=dana&amp;password=1234
# נתונים אישיים שולחים בבודי ולא בquery
#
# GET /search?q=rock &amp; roll
# אמור להיות חלק מהנתיב כמו הראשון
