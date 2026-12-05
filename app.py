from flask import Flask, jsonify, request
app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"},
]

@app.route("/mahasiswa", methods=["GET"])
def semua_mahasiswa():
  return jsonify(mahasiswa), 200
  
if __name__ == "__main__":
  app.run(debug=True)
