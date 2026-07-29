from models import *
l1=Library()
authors=l1.get_all_authors()
for author in authors:
    print(author.id,author.name,author.family)
l1=Library()
publishers=l1.get_all_publishers()
for publisher in publishers:
    print(publisher.id,publisher.name,publisher.address,publisher.phone_number,publisher.email)
l1.delete_author(12)
l1=Library()
books=l1.get_all_books()
for book in books:
    print(book.title)
    print(book.publisher.name)
    print(book.designer.name)
    print(book.designer.family)
    print("------------------")