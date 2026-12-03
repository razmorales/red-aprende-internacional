from app import database
import sqlite3
import unittest
from app.recorrido import importe, propias, grupos_confirmados, ACTORES

class TestRecorrido(unittest.TestCase):
    def setUp(self):
        self.db=database.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE enrollments(id TEXT,group_id TEXT,student_id TEXT,status TEXT,reserved_at TEXT)')
        self.actor=ACTORES['Estudiante demo']
        self.db.executemany('INSERT INTO enrollments VALUES (?,?,?,?,?)', [
            ('a','g1',self.actor['id'],'confirmed','1'),('b','g2',self.actor['id'],'reserved','2'),('c','g3','other','confirmed','3')])
    def test_importe_original(self):
        self.assertEqual(importe(4550,'EUR'),'45.50 EUR')
    def test_propio_historial(self):
        self.assertEqual(propias(self.db,self.actor),['b','a'])
    def test_solo_confirmadas(self):
        self.assertEqual(grupos_confirmados(self.db,self.actor),{'g1'})
    def test_rechazo_otro_rol(self):
        with self.assertRaises(PermissionError): propias(self.db,ACTORES['Dirección demo'])
