"""Entrada Cloud: falla de forma cerrada si no hay conexión PostgreSQL."""
import os
import runpy
from pathlib import Path
import streamlit as st
from app import database

os.environ['RAI_REQUIRE_POSTGRES'] = '1'
try:
    if not os.environ.get('RAI_DATABASE_URL'):
        # Secretos de nivel raíz de Community Cloud; nunca se imprimen.
        os.environ['RAI_DATABASE_URL'] = str(st.secrets['RAI_DATABASE_URL'])
    database.configured_path('unused')
except (KeyError, FileNotFoundError, ValueError, RuntimeError):
    st.error('Configura el secreto RAI_DATABASE_URL en la aplicación.')
    st.stop()
try:
    runpy.run_path(str(Path(__file__).with_name('interfaz.py')), run_name='__main__')
except database.DB_ERRORS:
    st.error('Base PostgreSQL no disponible. Revisa la configuración de forma privada.')
    st.stop()
