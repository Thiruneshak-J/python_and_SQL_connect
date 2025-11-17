from tabulate import tabulate;
import mysql.connector;
con=mysql.connector.connect(host="localhost",user="root",password="*******",database="python_db")

def insert(name,age,dept,city):
    res=con.cursor()
    sql="insert into users(name,age,dept,city) values(%s,%s,%s,%s);"
    user=(name,age,dept,city)
    res.execute(sql,user)
    con.commit()
    print("insert sucessfully")

def update(name,age,dept,city,id):
    res=con.cursor()
    sql="update users set name=%s,age=%s,dept=%s,city=%s where id=%s;"
    user=(name,age,dept,city,id)
    res.execute(user,sql)
    con.commit()
    print("update sucessfully")

def delete(id):
    res=con.cursor()
    sql="delete from users where id=%s;"
    user=(id)
    res.execute(user,sql)
    con.commit()
    print("deleted sucessfully")

def select():
    res=con.cursor()
    sql="select * from users;"
    res.execute(sql)
    result=res.fetchall()
    print(tabulate(result,headers=["id","name","age","dept","city"]))

print("enter the choice for sql operations:\n 1.insert the data\n 2.update the data\n 3.delete the data \n 4.display of data\n 5.exit\n")
while True:
    ch=int(input("enter the choice:"))
    
    if ch==1:
        print("enter the data to insert:")
        name=input("enter the name:")
        age=int(input("enter the age:"))
        dept=input("enter the department:")
        city=input("enter the city:")
        insert(name,age,dept,city)
    
    elif ch==2:
        print("enter the data to update:")
        id=int(input("enter the ID:"))
        name=input("enter the name:")
        age=int(input("enter the age:"))
        dept=input("enter the department:")
        city=input("enter the city")
        update(id,name,age,dept,city)
    
    elif ch==3:
        print("enter the data to delete:")
        id=int(input("enter the id:"))
        delete(id)
    
    elif ch==4:
        select()

    elif ch==5:
        quit()
    
    else:
        print("invalid , enter correct choice")





