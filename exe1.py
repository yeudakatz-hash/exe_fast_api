from itertools import product

#1

# client:
# המשתמש לוחץ על כפתור הירשם
# הצגת ההודעה
#
# server:
#  החלטה איזה Status Code להחזיר.
# בדיקה שהאימייל עדיין לא רשום
#
# database
# שמירה לטווח ארוך



#2

# get http://127.0.0.1:8000/products      מביא  את כל המוצרים
# get http://127.0.0.1:8000/products/3     מביא מוצר מספר 3
# post   http://127.0.0.1:8000/product     יהיה פונקצעה שאחראית להוסיף מוצר
# put http://127.0.0.1:8000/products/3      עדכון מוצר ספציפי
# delete http://127.0.0.1:8000/products/3    מחיקת מוצר ספציפי



#3

# הבקשה הצליחה
# סטטוס קוד 200
#
# הנתונים בjson
# Content-Type: application/json
#
# שם המשתמש:The Octocat
# 8 ריפוסיטורים
#
# אין לו תיאור


#4

# create: 201
# read: 200
# update: 200
# delete: 204


#5

# 1: 201
# 2: 404
# 3: 409
# 4: 204
# 5: 400
# 6: 500