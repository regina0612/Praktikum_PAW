
from pyramid_mahasiswa.models import Matakuliah
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPBadRequest


# GET: Menampilkan semua data mata kuliah
@view_config(
    route_name="matakuliah_list",
    request_method="GET",
    renderer="json"
)
def get_all_matakuliah(request):
    data = request.dbsession.query(Matakuliah).all()

    return [mk.to_dict() for mk in data]


# GET: Menampilkan detail mata kuliah berdasarkan ID
@view_config(
    route_name="matakuliah_detail",
    request_method="GET",
    renderer="json"
)
def get_matakuliah_by_id(request):
    matakuliah_id = int(request.matchdict["id"])

    matakuliah = request.dbsession.query(Matakuliah).filter_by(
        id=matakuliah_id
    ).first()

    if matakuliah is None:
        request.response.status = 404
        return {
            "message": "Data mata kuliah tidak ditemukan"
        }

    return matakuliah.to_dict()

# POST: Menambahkan data mata kuliah
@view_config(
    route_name="matakuliah_list",
    request_method="POST",
    renderer="json"
)
def create_matakuliah(request):
    try:
        data = request.json_body
    except (ValueError, TypeError):
        raise HTTPBadRequest(
            json_body={"message": "Format JSON tidak valid"}
        )

    required_fields = [
        "kode_mk",
        "nama_mk",
        "sks",
        "semester"
    ]

    # Validasi data wajib
    for field in required_fields:
        if field not in data or data[field] is None or data[field] == "":
            raise HTTPBadRequest(
                json_body={"message": f"{field} wajib diisi"}
            )

    # Membuat objek mata kuliah baru
    matakuliah = Matakuliah(
        kode_mk=data["kode_mk"],
        nama_mk=data["nama_mk"],
        sks=data["sks"],
        semester=data["semester"]
    )

    request.dbsession.add(matakuliah)
    request.dbsession.flush()
    request.dbsession.commit()

    return {
        "message": "Mata kuliah berhasil ditambahkan",
        "data": matakuliah.to_dict()
    }

# PUT: Mengubah data mata kuliah berdasarkan ID
@view_config(
    route_name="matakuliah_detail",
    request_method="PUT",
    renderer="json"
)
def update_matakuliah(request):
    matakuliah_id = int(request.matchdict["id"])

    matakuliah = request.dbsession.query(Matakuliah).filter_by(
        id=matakuliah_id
    ).first()

    if matakuliah is None:
        request.response.status = 404
        return {
            "message": "Data mata kuliah tidak ditemukan"
        }

    try:
        data = request.json_body
    except (ValueError, TypeError):
        raise HTTPBadRequest(
            json_body={"message": "Format JSON tidak valid"}
        )

    required_fields = [
        "kode_mk",
        "nama_mk",
        "sks",
        "semester"
    ]

    for field in required_fields:
        if field not in data or data[field] is None or data[field] == "":
            raise HTTPBadRequest(
                json_body={"message": f"{field} wajib diisi"}
            )

    matakuliah.kode_mk = data["kode_mk"]
    matakuliah.nama_mk = data["nama_mk"]
    matakuliah.sks = data["sks"]
    matakuliah.semester = data["semester"]

    request.dbsession.commit()

    return {
        "message": "Data mata kuliah berhasil diperbarui",
        "data": matakuliah.to_dict()
    }

# DELETE: Menghapus data mata kuliah berdasarkan ID
@view_config(
    route_name="matakuliah_detail",
    request_method="DELETE",
    renderer="json"
)
def delete_matakuliah(request):
    matakuliah_id = int(request.matchdict["id"])

    matakuliah = request.dbsession.query(Matakuliah).filter_by(
        id=matakuliah_id
    ).first()

    if matakuliah is None:
        request.response.status = 404
        return {
            "message": "Data mata kuliah tidak ditemukan"
        }

    request.dbsession.delete(matakuliah)
    request.dbsession.commit()

    return {
        "message": "Data mata kuliah berhasil dihapus"
    }
