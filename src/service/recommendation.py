from src.model.book import Book, Post
from fastapi import Request
import src.data.book as data
import numpy as np
import os, random


class Recommendation:
  """ The Recommendation manager system """
  _instance = None
  def __new__(cls, *args, **kwargs):
    if cls._instance is None:
      cls._instance = super().__new__(cls)
      cls._instance.count = 0
      if(os.path.exists('./weights.npy')):
        cls._instance.weights = np.load('./weights.npy')
      else:
        books = data.read_all()
        cls._instance.weights = np.zeros((len(books),len(books)))
    return cls._instance
  
  """ def __init__(self):
    self.count = 0
    if(os.path.exists('./weights.npy')):
        self.weights = np.load('./weights.npy')
    else:
        books = data.read_all()
        self.weights = np.zeros((len(books),len(books))) """
    
  def normalize_weights(self):
    for n in range(self.weights.shape[0]):
        self.normalize_row(n)
  def normalize_row(self,i: int):
    row = self.weights[i]
    total = np.sum(row)
    if total != 0:
      row = row / total
    else:
      print(f"Error encountered at dividing {row} by {total}")
    self.weights[i] = row

  def save(self):
    np.save('./weights.npy',self.weights)

  def updateCount(self):
    self.count += 1
    if(self.count > 5):
        print('Count reached, saving weights')
        self.count = 0
        self.save()

  def visitBook(self, previous: int ,current: int): # Called by Profile
    if(previous == 0 or current == 0): return # Ignore first transition from a new profile
    if(current == previous): return # Ignore loop
    previous -= 1
    current -= 1
    self.weights[previous,current] += 1
    self.normalize_row(previous)
    self.updateCount()
    # self.normalize_weights()
    
  def recommend(self, id) ->list[Book] | None:
    """ Retrieve recommended books based on the markov chain. """
    if(id == 0 or self.weights[id - 1].sum() == 0): return data.read_all()
    id -= 1
    possibilities = random.choices(data.read_all(),weights=self.weights[id], k=3)
    return set(possibilities)
