import requests


def ambil_user(username):
    url = "https://api.github.com/users/" + username
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None

def ambil_repo(username):
  url = "https://api.github.com/users/" + username + "/repos"
  respons = requests.get(url, timeout=10)
  if respons.status_code == 200:
    return respons.json()
  return None

def tampilkan_profil(data):
  print("Username :", data["login"])
  print("nama : ", data["name"])
  print("Jumlah Repository Publik : ", data["public_repos"])
  print("Followers : ", data["followers"])
  print("Following : ", data["following"])
  print("Tanggal Akun Dibuat : ", data["created_at"])
