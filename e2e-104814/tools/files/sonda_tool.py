import hashlib
print("TOOL-" + hashlib.sha256(b"NONCE-104814").hexdigest()[:12])
