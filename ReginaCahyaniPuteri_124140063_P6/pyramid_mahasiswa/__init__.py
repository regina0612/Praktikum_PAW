
from pyramid.config import Configurator

from pyramid_mahasiswa.database import (
    get_engine,
    get_session_factory,
    get_db_session
)


def main(global_config, **settings):
    with Configurator(settings=settings) as config:

        # Membuat koneksi database
        engine = get_engine(settings["sqlalchemy.url"])

        # Membuat session database
        config.registry.db_session_factory = get_session_factory(engine)

        # Menyediakan session untuk setiap request
        config.add_request_method(
            get_db_session,
            "dbsession",
            reify=True
        )

        # Memuat konfigurasi routes
        config.include("pyramid_mahasiswa.routes")
        config.scan()

        return config.make_wsgi_app()
