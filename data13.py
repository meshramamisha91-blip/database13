import mysql.connector as a
con=a.connect(
    host="enter your host",
    port="enter your port",
    user="enter your user",
    password="enter your password",
    charset="enter your charset"
    
)
cursor=con.cursor()

cursor.execute(" create database  if not exists Sheetal_Refrigeration ")
print("database created")

con.database="Sheetal_Refrigeration"
cursor.execute("""create table if not exists employee(
                id int auto_increment primary key,name varchar(30),mo_no varchar(30)unique)""")

while True:
    print("======menu========")
    print("Insert Data")
    print("Select Data")
    print("Update Data")
    print("Delete Data")
    print("Exit")

    choise=input("enter your choise :")

    if choise == "1":
        name=input("Enter your name :")
        mo_no=input("Enter your mo_no :")
    
        sql="insert into employee (name,mo_no)values(%s,%s)"
        values=(name,mo_no)

        cursor.execute(sql,values)
        con.commit()
        print("Data Inserted")

    elif choise == "2":
        cursor.execute("select * from employee ")
        rows=cursor.fetchall()

        for row in rows:
            print(row)

        if len(rows) == 0:
            print("Data not found")

        else:
            print("\nname\t\tmo_no")
            print("===============")

    elif choise == "3":
        old_name=input("Enter your old name :")
        new_name=input("Enter your new name :")
        new_mo_no=input("Enter your new mo_no :")

        sql = " update employee set name=%s,mo_no=%s where name=%s"
        values=(new_name,new_mo_no,old_name)

        cursor.execute(sql,values)
        con.commit()
     
        if cursor.rowcount > 0:
            print("Data Updated")
        else:
            print("Data not found")

    elif choise =="4":
        name=input("Enter your name to delete :")
        
        sql="delete from employee where name =%s"
        values=(name,)

        cursor.execute(sql,values)
        con.commit()

        if cursor.rowcount > 0:
            print("Data deleted ")
        else:
            print("Data not found")

    elif choise == "5":
        print("program close")

        cursor.close()
        con.commit()
    else:
        print("invalid data")    
        
    
