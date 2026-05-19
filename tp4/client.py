import xmlrpc.client
# buat stub/skeleton (proxy) pada client
s = xmlrpc.client.ServerProxy('http://localhost:8008')
 
print("Daftar pilihan calon: ")
print(s.show_calon())
print("Silahkan pilih calon")
calon = input()
print(s.pilih_calon(calon))
print(s.perolehan_voting())
