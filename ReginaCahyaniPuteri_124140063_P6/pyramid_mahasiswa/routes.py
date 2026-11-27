def includeme(config):
    # Route untuk mengambil semua data dan menambahkan mata kuliah
    config.add_route(
        "matakuliah_list",
        "/api/matakuliah"
    )

    # Route untuk mengambil detail, mengubah, dan menghapus mata kuliah
    config.add_route(
        "matakuliah_detail",
        "/api/matakuliah/{id}"
    )
