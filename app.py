# ***********student login system.********
import mysql.connector as sql
import streamlit as st

# creating connection to database
mydb=sql.connect(
    host="localhost",
    user="root",
    password="Dy@221718",     
    database="student_form"
)

mycursor=mydb.cursor()
print("connection set")

def main():
# ***********register application***************
    st.title('Student registration form')
    name=st.text_input("enter your name")
    email=st.text_input("enter your email")
    roll_num=st.number_input('enter roll_num')
    age=st.number_input('enter age')
    gender=st.selectbox('select gender',['male','female','other'])

    btn1=st.button('register')
    if btn1:
        query="insert into users (name,email,roll_num,age,gender) values (%s,%s,%s,%s,%s);"
        val=(name,email,roll_num,age,gender)
        mycursor.execute(query,val)
        mydb.commit()
        st.success("Hi!,you register successfully")
        st.balloons()
    
# # if already register(for login)
#     st.write('if already register click here for login')
#     btn2=st.button('login')
#     if btn2:
#         st.title('Student login form')
#         name1=st.text_input("Enter your valid register name")
#         email1=st.text_input("enter your register email")
#         query1="select*from users where name=%s and email=%s;"
#         val1=(name1,email1)
#         mycursor.execute(query1,val1)
#         data=mycursor.fetchall()
#         for row in data:
#             st.write(row)

if __name__=="__main__":
    main()    