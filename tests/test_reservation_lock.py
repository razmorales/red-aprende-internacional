"""Verificación de espera acotada y restauración del timeout de SQLite."""
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from app import enrollments


class ReservationLockTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        path = Path(self.tmp.name) / 'locks.sqlite3'
        self.holder = sqlite3.connect(path)
        self.contender = sqlite3.connect(path)
        self.holder.execute('CREATE TABLE probe (id INTEGER PRIMARY KEY)')
        self.contender.execute('PRAGMA busy_timeout=200')

    def tearDown(self):
        self.contender.close()
        self.holder.close()
        self.tmp.cleanup()

    def test_acquires_lock_and_restores_timeout(self):
        with self.contender:
            enrollments._begin_reservation(self.contender)
            self.assertTrue(self.contender.in_transaction)
            self.assertEqual(self.contender.execute('PRAGMA busy_timeout').fetchone()[0], 200)
            self.contender.execute('INSERT INTO probe VALUES (1)')
        self.assertEqual(self.holder.execute('SELECT COUNT(*) FROM probe').fetchone()[0], 1)

    def test_retries_busy_then_acquires_lock(self):
        self.holder.execute('BEGIN IMMEDIATE')
        with patch.object(enrollments, 'sleep', side_effect=lambda _: self.holder.rollback()) as retry:
            with self.contender:
                enrollments._begin_reservation(self.contender)
                self.assertTrue(self.contender.in_transaction)
                self.contender.execute('INSERT INTO probe VALUES (1)')
            self.assertGreaterEqual(retry.call_count, 1)
        self.assertEqual(self.contender.execute('PRAGMA busy_timeout').fetchone()[0], 200)
        self.assertEqual(self.holder.execute('SELECT COUNT(*) FROM probe').fetchone()[0], 1)

    def test_timeout_does_not_write_and_restores_timeout(self):
        self.holder.execute('BEGIN IMMEDIATE')
        self.contender.execute('PRAGMA busy_timeout=45')
        with self.assertRaises(sqlite3.OperationalError) as error:
            with self.contender:
                enrollments._begin_reservation(self.contender)
        self.assertEqual(error.exception.sqlite_errorcode & 255, sqlite3.SQLITE_BUSY)
        self.assertFalse(self.contender.in_transaction)
        self.assertEqual(self.contender.execute('PRAGMA busy_timeout').fetchone()[0], 45)
        self.holder.rollback()
        self.assertEqual(self.holder.execute('SELECT COUNT(*) FROM probe').fetchone()[0], 0)

    def test_other_error_is_not_retried(self):
        self.contender.execute('BEGIN IMMEDIATE')
        with patch.object(enrollments, 'sleep') as retry:
            with self.assertRaises(sqlite3.OperationalError):
                enrollments._begin_reservation(self.contender)
            retry.assert_not_called()
        self.assertEqual(self.contender.execute('PRAGMA busy_timeout').fetchone()[0], 200)
        self.contender.rollback()


if __name__ == '__main__':
    unittest.main()
