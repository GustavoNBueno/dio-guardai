import sqlite3
import subprocess
import hashlib

API_SECRET = "sk-live-9876543210-chave-hardcoded"

def buscar_usuario(username):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    # Vulnerável a SQL Injection
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchall()

def ping_host(host):
    # Vulnerável a OS Command Injection
    subprocess.run(f"ping -n 1 {host}", shell=True)

def hash_senha(senha):
    # Algoritmo criptográfico fraco (MD5)
    return hashlib.md5(senha.encode()).hexdigest()
