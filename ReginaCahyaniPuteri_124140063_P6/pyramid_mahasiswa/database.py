
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from pyramid_mahasiswa.models import Base, Matakuliah


def get_engine(database_url):
    return create_engine(database_url)


def get_session_factory(engine):
    return sessionmaker(bind=engine)


def get_db_session(request):
    session = request.registry.db_session_factory()

    request.add_finished_callback(
        lambda request: session.close()
    )

    return session

def seed_matakuliah(session):
    data_matakuliah = [
        {
            "kode_mk": "IF101",
            "nama_mk": "Algoritma dan Pemrograman",
            "sks": 3,
            "semester": 1
        },
        {
            "kode_mk": "IF102",
            "nama_mk": "Struktur Data",
            "sks": 3,
            "semester": 2
        },
        {
            "kode_mk": "IF103",
            "nama_mk": "Basis Data",
            "sks": 3,
            "semester": 3
        }
    ]

    for data in data_matakuliah:
        existing = session.query(Matakuliah).filter_by(
            kode_mk=data["kode_mk"]
        ).first()

        if not existing:
            session.add(Matakuliah(**data))

    session.commit()
