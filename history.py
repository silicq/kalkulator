import json
import time
import os

# ex [{"timestamp": time.time(), "sentence": "10-5", "result": 5}]

class Database():
    def __init__(self, location):
        self.location = location
        folder = os.makedirs(location, exist_ok=True)
        print(os.listdir(location))
        #self.sums = 
    
    def safe(self):
        pass