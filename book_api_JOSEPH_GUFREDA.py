# Joseph Gufreda
# Module 4 Lab - Case Study: Python APIs
# This API will allow for creating, reading, updating, and deleting book objects in a Flask application

from flask import Flask, request # Imports required package
from flask_sqlalchemy import SQLAlchemy # Imports required package
app = Flask(__name__) # Sets app variable

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db' # Points to database
db = SQLAlchemy(app) # Names database

class Book(db.Model):
	id = db.Column(db.Integer, primary_key=True)
	book_name = db.Column(db.String(80), unique=True, nullable=False)
	author = db.Column(db.String(120), nullable=False)
	publisher = db.Column(db.String(120), nullable=False)
	
	def __repr__(self):
		return f"{self.book_name} - {self.author} - {self.author} - {self.publisher}"	

@app.route('/') # Says 'Hello!' on / page
def index():
	return 'Hello!'

@app.route('/books') # Returns list of all books
def get_books():
	books = Book.query.all()
	
	output = []
	for book in books:
		book_data = {'name': book.name, 'author': book.author, 'publisher': book.publisher}
		output.append(book_data)
	return {"books": output}
	
@app.route('/books/<id>') # Assigns an ID number to each book
def get_book(id):
	book = Book.query.get_or_404(id)
	return {'name': book.name, 'author': book.author, 'publisher': book.publisher}
	
@app.route('/books/', methods=['POST']) # Allows POST to add a book
def add_book():
	book = Book(name=request.json['name'], author=request.json['author'], publisher=request.json['publisher'])
	db.session.add(book)
	db.session.commit()
	return {'id': book.id}
	
@app.route('/books/<id>'), methods=['DELETE'] # Allows for delete of book
def delete_book():
	book = Book.query.get(id)
	if drink is None:
		return {"error": "not found"}
	db.session.delete(book)
	db.session.commit()
	return {"message": "Deleted"}
	