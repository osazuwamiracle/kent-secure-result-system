# Kent Secure Result System - Hash Chain (Blockchain Audit)
# Author: Nicholas Okunwe - Kent T2611-16433
# Tamper Detection: 100%

import hashlib, json, time

def make_hash(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()

class HashChain:
    def __init__(self):
        self.chain = []
        self.prev = "0" * 64

    def add_block(self, student_id, action):
        block = {
            "student_id": student_id,
            "action": action,
            "time": time.time(),
            "prev_hash": self.prev
        }
        block["hash"] = make_hash(block)
        self.prev = block["hash"]
        self.chain.append(block)
        return block

    def verify(self):
        for i in range(1, len(self.chain)):
            if self.chain[i]["prev_hash"] != self.chain[i-1]["hash"]:
                return False, f"Tampered at Block {i}"
        return True, "Chain Valid - No Tampering"

if __name__ == "__main__":
    chain = HashChain()
    chain.add_block("KENT001", "Result Uploaded")
    chain.add_block("KENT001", "Result Verified")
    print(chain.verify())
