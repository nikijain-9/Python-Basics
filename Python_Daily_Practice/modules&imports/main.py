# import db_utils as db
# from db_utils import *
# from db_utils import connect_db
# from db_utils import random, connect_db
from utils import db_utils as db

def check_db_connection():
    return db.connect_db(), db.random()

print(check_db_connection()) 