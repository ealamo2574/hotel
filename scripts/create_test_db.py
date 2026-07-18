"""Crea la base de datos de test si no existe."""

import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

conn = psycopg2.connect(
    dbname='postgres',
    user='postgres',
    password='ealamo',
    host='localhost',
    port=5432,
)
conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
cur = conn.cursor()

cur.execute("SELECT 1 FROM pg_database WHERE datname = 'hotel_test'")
exists = cur.fetchone()

if not exists:
    cur.execute('CREATE DATABASE hotel_test')
    print('Base de datos hotel_test creada.')
else:
    print('Base de datos hotel_test ya existe.')

cur.close()
conn.close()
