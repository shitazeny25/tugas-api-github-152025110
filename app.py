from flask import Flask, jsonify, request
app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"},
]

@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
  return jsonify(mahasiswa), 200

@app.route("/mahasiswa/<int:id>", methods=["GET"])
def satu_mahasiswa(id):
    for m in mahasiswa:
        if m["id"] == id:
            return jsonify(m), 200
    return jsonify({"pesan": "Data tidak ditemukan"}), 404

@app.route("/mahasiswa", methods=["POST"])
def tambah_mahasiswa():
  data = request.get_json(silent=True) or {}
  if not data.get("nama") or not data.get("nim"):
        return jsonify({"pesan": "Nama dan NIM wajib diisi"}), 400
  id_baru = max((m["id"] for m in mahasiswa), default=0) + 1
  baru = {
      "id": id_baru,
      "nama": data["nama"],
      "nim": data["nim"],
      "jurusan": data.get("jurusan", ""),
  }
  mahasiswa.append(baru)
  return jsonify(baru), 201

@app.route("/mahasiswa/<int:id>", methods=["PUT"])
def edit_mahasiswa(id):
  data = request.get_json(silent=True) or {}

  for m in mahasiswa:
      if m["id"] == id:
          m["nama"] = data.get("nama", m["nama"])
          m["nim"] = data.get("nim", m["nim"])
          m["jurusan"] = data.get("jurusan", m["jurusan"])
          return jsonify(m), 200

  return jsonify({"pesan": "Data tidak ditemukan"}), 404

@app.route("/mahasiswa/<int:id>", methods=["DELETE"])
def hapus_mahasiswa(id):
  for m in mahasiswa:
        if m["id"] == id:
          mahasiswa.remove(m)
          return jsonify(({"pesan": "Data berhasil dihapus"})), 200
  return jsonify({"pesan": "Data tidak ditemukan"}), 404

if __name__ == "__main__":
  app.run(debug=True)
