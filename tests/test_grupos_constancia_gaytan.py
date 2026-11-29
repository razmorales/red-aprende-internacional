import os
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from app import academics, auth, courses, groups, group_ui
from app.certificate_pdf import render_pdf

class GroupUITests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.db = academics.connect(Path(self.tmp.name)/"test.sqlite3")
        self.addCleanup(self.db.close)
        self.director = dict(id="d", role="international_director", active=True)
        self.coord = dict(id="c", role="country_coordinator", country="MX", active=True)
        self.cid = courses.create(self.db,self.director,dict(name="Piloto",description="Demo",objectives="Practicar",attendance_min=80,grade_min=70))["id"]
        courses.publish(self.db,self.director,self.cid)
        self.tid = auth.create_user(self.db,"teacher_demo","fake-test-password","teacher")
        env = patch.dict(os.environ, {"RAI_TEACHER_COURSES":json.dumps({self.cid:[self.tid]})})
        env.start(); self.addCleanup(env.stop)
    def create(self):
        return group_ui.crear(self.db,self.coord,self.cid,"Grupo piloto",self.tid,10)
    def test_create_price_open(self):
        g=self.create()
        self.assertEqual(g["status"],"draft")
        with self.assertRaises(groups.GroupError):
            groups.open_enrollment(self.db,self.coord,g["id"])
        groups.set_price(self.db,self.director,g["id"],"350.00")
        self.assertEqual(groups.open_enrollment(self.db,self.coord,g["id"])["status"],"open")
    def test_scope(self):
        with self.assertRaises(PermissionError):
            group_ui.crear(self.db,self.director,self.cid,"X",self.tid,1)
        g=self.create()
        with self.assertRaises(PermissionError):
            groups.open_enrollment(self.db,dict(self.coord,country="CO"),g["id"])
    def test_teacher_not_enabled(self):
        with patch.dict(os.environ,{"RAI_TEACHER_COURSES":"{}"}):
            with self.assertRaises(groups.GroupError):
                self.create()
    def test_inactive_teacher(self):
        with self.db:
            self.db.execute("UPDATE users SET active=0 WHERE id=?", (self.tid,))
        with self.assertRaises(groups.GroupError):
            self.create()
    def test_invalid_capacity(self):
        with self.assertRaises(groups.GroupError):
            group_ui.crear(self.db,self.coord,self.cid,"X",self.tid,0)

class CertificatePDFTests(unittest.TestCase):
    def setUp(self):
        self.item=dict(id="DEMO-001",student_name="Participante demo",course_name="Curso piloto",group_name="Grupo A",issued_at="2026-11-29T10:00:00+00:00")
    def test_pdf(self):
        self.assertTrue(render_pdf(self.item).startswith(b"%PDF-"))
    def test_invalidated(self):
        with self.assertRaises(ValueError):
            render_pdf(dict(self.item,invalidated_at="2026-11-29"))
    def test_missing(self):
        with self.assertRaises(ValueError):
            render_pdf(dict(self.item,id=""))
