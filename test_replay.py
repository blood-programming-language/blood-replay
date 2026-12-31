import unittest,copy
from replay import verify,compare,digest
def sample(value):
    p={"allow":["read"],"steps":2,"compiler":"blood"}
    prev=digest({"schema_version":2,"policy":p})
    row={"seq":0,"action":{"tool":"read","path":"a"},"result":{"ok":True,"value":value},"prev_hash":prev}
    row["hash"]=digest(row)
    return {"schema_version":2,"policy":p,"entries":[row],"stop_reason":"done","final_hash":digest({"last":row["hash"],"count":1,"stop_reason":"done"})}
class ReplayTests(unittest.TestCase):
    def test_verified_and_compare(self):
        a=sample("hello");b=sample("world")
        self.assertTrue(verify(a,a["final_hash"]));self.assertTrue(compare(a,a)["equal"]);self.assertFalse(compare(a,b)["equal"])
    def test_tamper_and_truncate(self):
        a=sample("hello");b=copy.deepcopy(a);b["entries"][0]["result"]["value"]="tampered"
        self.assertFalse(verify(b));a["entries"]=[];self.assertFalse(verify(a))
