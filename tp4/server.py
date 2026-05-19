from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler

class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ('/RPC2',)

list_calon = {"Calon 1":0, "Calon 2": 0}

def show_calon():
    return list(list_calon.keys())

def pilih_calon(calon):
    if calon in list_calon:
        list_calon[calon] +=1
        return "Terima kasih sudah melakukan voting"       
    else:
        return "golput ya"

def perolehan_voting():
    return ("perolehan voting: "), list_calon

with SimpleXMLRPCServer(("localhost", 8008), requestHandler=RequestHandler) as server:
    server.register_introspection_functions()

    server.register_function(show_calon, "show_calon")
    server.register_function(pilih_calon, "pilih_calon")
    server.register_function(perolehan_voting, "perolehan_voting")
    server.serve_forever()
