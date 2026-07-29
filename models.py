import sqlite3
class Roll:
    """
    Represents a roll with an ID and a name.
    """
    id:int=0
    name:str=""
class Staff:
    """
    Represents a staff member with basic identity and role information.
    """
    id:int=0
    name:str=""
    family:str=""
    national_code:int=0
    rolls:Roll=None
class Member:
    """
    Represents a member with identity, contact, and membership dates.
    """
    id:int=0
    name:str=""
    family:str=""
    national_code:int=0
    registration_date:int=0
    expiration_date:int=0
class Author:
    """
    Represents an author with basic identity information.
    """
    id:int=0
    name:str=""
    family:str=""
    def __init__ (self,id,name,family):
        self.id=id
        self.name=name
        self.family=family
def insert(author:Author):
    cn=sqlite3.connect("library.db")
    cr=cn.cursor()
    s=f"insert into authors(name,family) values('{author.name}','{author.family}')"
    cr.execute(s)
    cn.commit()
a1=Author(0,"ali","rezaei")
insert(a1)
class Donor:
    """
    Represents a donor with an identification number, name, and national code.
    """
    id:int=0
    name:str=""
    national_code:int=0
class Publisher:
    """
    Represents a donor with an ID, name, and national code.
    """
    id:int=0
    name:str=""
    address:str=""
    phone_number:int=0
    email:str=""
    def __init__ (self,id,name,adress,phone_number,email):
        self.id=id
        self.name=name
        self.adress=adress
        self.phone_number=phone_number
        self.email=email
class Genre:
    """
    Represents a genre used for categorization.
    Attributes: id (int): The unique identifier for the genre.
    name (str): The name of the genre.
    """
    id:int=0
    name:str=""
class Designer:
    """
    Represents a designer entity.
    Attributes: id (int): The unique identifier for the designer.
    name (str): The first name of the designer.
    family (str): The last name (surname) of the designer.
    """
    id:int=0
    name:str=""
    family:str=""
    def __init__ (self,id,name,family):
        self.id=id
        self.name=name
        self.family=family
class Source:
    """
    Represents the origin or reference source of a document or item.
    Attributes: id (int): The unique identifier for the source.
    name (str): The title or name of the source.
    author_name (str): The name of the author associated with this source.
    """
    id:int=0
    name:str=""
    author_name:str=""
class Translator:
    """
    Represents a translator responsible for converting text between languages.
    Attributes: id (int): The unique identifier for the translator.
    name (str): The first name of the translator.
    family (str): The last name (surname) of the translator.
    """
    id:int=0
    name:str=""
    family:str=""
class Book:
    """
    Represents a book entity containing details and relations to related entities.
    Attributes: id (int): The unique identifier for the book.
    title (str): The title of the book.
    year_of_publication (int): The year the book was published.
    price (int): The price of the book.
    print_turn (int): The edition or print run number of the book.
    circulation (int): The print run size or number of copies printed.
    isbn (int): The International Standard Book Number.
    publisher (Publisher | None): The publisher associated with the book.
    designer (Designer | None): The cover/layout designer of the book.
    sources (list[Source]): A list of sources or references for the book.
    translators (list[Translator]): A list of translators who translated the book.
    authors (list[Author]): A list of authors who wrote the book.
    genres (list[Genre]): A list of genres categorized under the book.
    donors (list[Donor]): A list of donors associated with the book.
    """
    id:int=0
    title:str=""
    year_of_publication:int=0
    price:int=0
    print_turn:int=0
    circulation:int=0
    isbn:int=0
    publisher:Publisher=None
    designer:Designer=None
    sources:list[Source]=[]
    translators:list[Translator]=[]
    authors:list[Author]=[]
    genres:list[Genre]=[]
    donors:list[Donor]=[]
    def __init__ (self,id,title,year_of_publication,price,print_turn,circulation,isbn):
        self.id=id
        self.title=title
        self.year_of_publication=year_of_publication
        self.price=price
        self.print_turn=print_turn
        self.circulation=circulation
        self.isbn=isbn
class Rent:
    """
    Represents a rental transaction record in the library system.
    Attributes: id (int): The unique identifier for the rental record.
    received_date (int): The date the book was rented (stored as an integer timestamp).
    return_date (int): The date the book is expected to be or was returned.
    book (Book | None): The book being rented.
    member (Member | None): The library member who is renting the book.
    staff (Staff | None): The staff member who processed the rental.
    """
    id:int=0
    received_date:int=0
    return_date:int=0
    book:Book=None
    member:Member=None
    staff:Staff=None
class Library:
    """
    Acts as the central management system for the library, holding all records and entities.
    Attributes: rolls (list[Roll]): A list of all user roles or defined permissions.
    staffs (list[Staff]): A list of all staff members employed at the library.
    members (list[Member]): A list of all registered library members.
    donors (list[Donor]): A list of all individuals or organizations that donated books.
    books (list[Book]): A list of all books available in the library collection.
    rents (list[Rent]): A list of all active and past rental transactions.
    publishers (list[Publisher]): A list of all publishers associated with the books.
    genres (list[Genre]): A list of all book categories/genres available.
    designers (list[Designer]): A list of all cover or layout designers.
    sources (list[Source]): A list of all reference sources or origins.
    translators (list[Translator]): A list of all translators involved in the library's collection.
    authors (list[Author]): A list of all authors whose works are in the library.
    """
    rolls:list[Roll]=[]
    staffs:list[Staff]=[]
    members:list[Member]=[]
    donors:list[Donor]=[]
    books:list[Book]=[]
    rents:list[Rent]=[]
    publishers:list[Publisher]=[]
    genres:list[Genre]=[]
    designers:list[Designer]=[]
    sources:list[Source]=[]
    translators:list[Translator]=[]
    authors:list[Author]=[]
    def get_all_authors(self):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s="select * from authors"
        result=list(cr.execute(s))
        authors=[]
        for author in result:
            authors.append(Author(author[0],author[1],author[2]))
        return authors
    def insert_author(self,author:Author):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"insert into authors(name,family) values('{author.name}','{author.family}')"
        cr.execute(s)
        cn.commit()
    def delete_author(self,id):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"delete from authors where id=('{id}')"
        cr.execute(s)
        cn.commit()
    def update_authors(self,author:Author):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"update student set name=('{author.name}'),family=('{author.family}') where id=('{author.id}')"
        cr.execute(s)
        cn.commit()
    def get_all_translators(self):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s="select * from translator"
        result=list(cr.execute(s))
        translators=[]
        for translator in result:
            translators.append(Translator(translator[0],translator[1],translator[2]))
        return translators
    def insert_translator(self,translator:Translator):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"insert into translators(name,family) values('{translator.name}','{translator.family}')"
        cr.execute(s)
        cn.commit()
    def update_authors(self,author:Author):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"update student set name=('{author.name}'),family=('{author.family}') where id=('{author.id}')"
        cr.execute(s)
        cn.commit()
    def get_all_genres(self):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s="select * from genres"
        result=list(cr.execute(s))
        genres=[]
        for genre in result:
            genres.append(Genre(genre[0],genre[1]))
        return genres
    def insert_genre(self,genre:Genre):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"insert into genres(name) values('{genre.name}')"
        cr.execute(s)
        cn.commit()
    def update_genres(self,genre:Genre):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"update genres set name=('{genre.name}') where id=('{genre.id}')"
        cr.execute(s)
        cn.commit()
    def get_all_sources(self):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s="select * from sources"
        result=list(cr.execute(s))
        sources=[]
        for source in result:
            sources.append(Source(source[0],source[1],source[2]))
        return sources
    def insert_source(self,source:Source):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"insert into sources(name,author_name) values('{source.name}','{source.author_name}')"
        cr.execute(s)
        cn.commit()
    def update_sources(self,source:Source):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"update sources set name=('{source.name}'),author_name=('{source.author_name}') where id=('{source.id}')"
        cr.execute(s)
        cn.commit()
    def get_all_designers(self):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s="select * from designers"
        result=list(cr.execute(s))
        designers=[]
        for designer in result:
            designers.append(Designer(designer[0],designer[1],designer[2]))
        return designers
    def insert_designer(self,designer:Designer):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"insert into designers(name,family) values('{designer.name}','{designer.family}')"
        cr.execute(s)
        cn.commit()
    def update_designers(self,designer:Designer):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"update designers set name=('{designer.name}'),family=('{designer.family}') where id=('{designer.id}')"
        cr.execute(s)
        cn.commit()
    def get_all_publishers(self):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s="select * from publishers"
        result=list(cr.execute(s))
        publishers=[]
        for publisher in result:
            publishers.append(Publisher(publisher[0],publisher[1],publisher[2],publisher[3],publisher[4]))
        return publishers
    def insert_publisher(self,publisher:Publisher):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"insert into publishers(name,address,phone_number,email) values('{publisher.name}','{publisher.address}','{publisher.phone_number}','{publisher.email}')"
        cr.execute(s)
        cn.commit()
    def update_publishers(self,publisher:Publisher):
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s=f"update publishers set name=('{publisher.name}'),family=('{publisher.address}'),phone_number=('{publisher.phone_number}'),email=('{publisher.email}' where id=('{publisher.id}')"
        cr.execute(s)
        cn.commit()
    def get_all_books(self):
        """
        retrieve all books from the database.

        returns:
        list[books]:a list containing all books stored in the database.
        """
        cn=sqlite3.connect("library.db")
        cr=cn.cursor()
        s="select * from books"
        result=list(cr.execute(s))
        books=[]
        publishers=self.get_all_publishers()
        designers=self.get_all_designers()
        for book in result:
            b=Book(book[0],book[1],book[2],book[3],book[4],book[5],book[6])
            for publisher in publishers:
                if publisher.id==book[7]:
                     b.publisher=publisher
            for designer in designers:
                 if designer.id==book[8]:
                     b.designer=designer
            books.append(b)
        return books