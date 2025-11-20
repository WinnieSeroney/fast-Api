    from fastapi import FastAPI`
    from pydantic import BaseModel

`
class book(BaseModel):
    title: str
    code: int

app = FastAPI()


books = []
@app.get('/')
def home():
    return 'API created successfully'

@app.get('/books')
def getbooks():
    return books

@app.get('/books')
def getbookbyid(id: int):
    result = books[id]
    return result

@app.post('/books')
def createbook(book: book):

    newitem = book
    books.append(newitem)
    return books