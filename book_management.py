import mysql.connector


class Bookmanagement:
    def __init__(self):
        try:
            self.conn = mysql.connector.Connect(
            host="localhost"
            user="root"
            password="root")

    self.cursor=self.con.cursor()




    self.cursor.execute("""create table books(book_id int primary key
    ,title varchar(120),author varchar(120),category varchar(120))),
    price decimal(10,2),stock int) """)

    print("Database is connected")



    def insert(self):
        try:
            id=int(input("Enter book id:"))
            title=(input("Enter title:")),
            author=(input("Enter author:"))
            category=int(input("Enter category:"))
            price=float(input("Enter price:"))
            stock=int(input("Enter stock :"))

        query=insert into books values (%s,%s,%s,%s,%s,%s)
        values = (id,title,author,category,price,stock)


        self.cursor.execute(query,values)
        self.conn.commit()

        print("book inserted successfully")


    def display(self):
         self.cursor.execute("select * from books")
         data = self.cursor.fetchall()
         if data:
             for i in data:
                 print(i)


    def search (self):
        id=int(input("Enter book id:"))
        self.cursor.execute(
        select * from books where book id = %s
        )
        data = self.cursor.fetchdone()
            if data:
                print(data)



    
    def update (self):
        id=int(input("Enter book id:"))
        price=float(input("Enter new price:"))
        self.cursor.execute("update books set price=%s where book_id =%s",
                            (price,id)
        )

        self.conn.commit()
        print("records updated")




    def delete (self):
            id=int(input("Enter book id:"))
            price=float(input("Enter new price:"))
            self.cursor.execute("delete from books where where book_id =%s",
                                (price,id)
            )
    
            self.conn.commit()
            print("book deleted")




    def below_500 (self):
                self.cursor.execute("select * from books where where price < 500",)
                                    
                )
        
                data=self.cursor.fetchall()
                for i in data:
                     print(i)

    def category (self):
         self.cursor.execute("select category,count(*)from books group by category",)
         data=self.cursor.fetchall()
                for i in data:
                    print(i)



    def close(self)
         


    
