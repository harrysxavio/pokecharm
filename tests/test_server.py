"""Pruebas HTTP reales sobre SQLite temporal."""
import json
import tempfile
import threading
import unittest
import urllib.request
import urllib.error
import uuid
from pathlib import Path
from server.app import make_server

class ApiTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.admin, self.device = "a"*32, "b"*32
        self.srv = make_server(str(Path(self.tmp.name)/"db.sqlite"),self.admin,self.device,0)
        self.thread = threading.Thread(target=self.srv.serve_forever,daemon=True)
        self.thread.start()
        self.url = "http://127.0.0.1:"+str(self.srv.server_port)
    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.thread.join()
        self.tmp.cleanup()
    def request(self,path,token,data=None):
        req=urllib.request.Request(self.url+path,data=None if data is None else json.dumps(data).encode(),
            headers={"Authorization":"Bearer "+token,"Content-Type":"application/json"})
        try:
            with urllib.request.urlopen(req,timeout=3) as res:
                return res.status,json.load(res)
        except urllib.error.HTTPError as err:
            return err.code,json.load(err)
    def test_delivery_retry_and_conflict(self):
        gift={"id":str(uuid.uuid4()),"kind":"creature","message":"Hola","creature":{"name":"Voltrix","element":"eléctrico"}}
        self.assertEqual(self.request("/v1/admin/gifts",self.admin,gift)[0],201)
        self.assertEqual(self.request("/v1/admin/gifts",self.admin,gift)[0],200)
        self.assertEqual(self.request("/v1/admin/gifts",self.admin,{**gift,"message":"Otro"})[0],409)
        self.assertEqual(self.request("/v1/device/inbox",self.device)[1]["gifts"],[gift])
        for _ in range(2):
            self.assertEqual(self.request("/v1/device/ack",self.device,{"id":gift["id"]})[0],200)
        self.assertEqual(self.request("/v1/device/inbox",self.device)[1]["gifts"],[])
    def test_auth_and_invalid_payload(self):
        self.assertEqual(self.request("/v1/device/inbox",self.admin)[0],401)
        self.assertEqual(self.request("/v1/admin/gifts",self.device,{})[0],401)
        self.assertEqual(self.request("/v1/admin/gifts",self.admin,{"id":"bad"})[0],400)
        self.assertEqual(self.request("/v1/device/ack",self.device,{"id":str(uuid.uuid4())})[0],404)

if __name__=="__main__":
    unittest.main()
