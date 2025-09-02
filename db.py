# database file

import sqlite3
import json
import datetime
import random

import config


con = sqlite3.connect(config.db_path, check_same_thread=False)

# =================================================================================================================================
# payment table ==================================================================================================================

# 0 id              -> int
# 1 uid             -> int
# 2 token           -> text
# 3 amount          -> real
# 4 result          -> text

symbols = 'qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM0123456789!@#$%^&*()\\/.><,\'"[]{}+_№@~'

def random_part():
    return ''.join(random.sample(symbols, 4))

def generate_token_64():
    return ''.join([random_part() for i in range(16)])

def generate_token_32():
    return ''.join([random_part() for i in range(8)])

def generate_token_16():
    return ''.join([random_part() for i in range(4)])

def generate_token_8():
    return ''.join([random_part() for i in range(2)])

def generate_token():
    f = [generate_token_16, 
         generate_token_32, 
         generate_token_64]
    
    return ''.join([random.choice(f)() for i in range(random.randint(2, 3))])


def create_payment(amount: float, uid: int) -> int:
    token = generate_token()
    lastrowid = con.cursor().execute('INSERT INTO payments (token, amount, uid) VALUES(?,?,?)', (token, amount, uid)).lastrowid
    con.commit()
    return {'id' : lastrowid, 'token' : token}


def accept_payment(id: int):
    result = '{"status" : "success"}'
    con.cursor().execute('UPDATE payments SET result=? WHERE id=?', (result, id))
    con.commit()


def remove_payment(id: int):
    con.cursor().execute('DELETE FROM payments WHERE id=?', (id, ))
    con.commit()


def check_payment(id: int) -> bool:
    result = con.cursor().execute('SELECT result FROM payments WHERE id=?', (id, )).fetchone()
    if result == None:
        return result
    else:
        return json.loads(result[0])
    

def get_payments() -> list:
    return con.cursor().execute('SELECT * FROM payments').fetchall()


def get_non_accepted_payments() -> list:
    return con.cursor().execute('SELECT * FROM payments WHERE result=?', ('{"status" : "wait"}', ))


def get_payment(id: int) -> list:
    return con.cursor().execute('SELECT * FROM payments WHERE id=?', (id, )).fetchone()

# payment table ==================================================================================================================
# =================================================================================================================================