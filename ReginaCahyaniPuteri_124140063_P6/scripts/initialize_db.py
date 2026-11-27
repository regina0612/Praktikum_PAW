
from pyramid_mahasiswa.database import (
    get_engine,
    get_session_factory,
    seed_matakuliah
)

from pyramid_mahasiswa.models import Matakuliah


DATABASE_URL = "postgresql+psycopg://postgres:Regina12.@localhost:5432/matakuliah_db"


def main():
    engine = get_engine(DATABASE_URL)
    SessionFactory = get_session_factory(engine)

    session = SessionFactory()

    try:
        seed_matakuliah(session)

        print("Data mata kuliah berhasil ditambahkan!")

        data = session.query(Matakuliah).all()

        for mk in data:
            print(mk.to_dict())

    finally:
        session.close()
        engine.dispose()


if __name__ == "__main__":
    main()
