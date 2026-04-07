import hashlib

def generate_hash(data):
    """
    Generate SHA-256 hash of given data
    """
    return hashlib.sha256(data.encode('utf-8')).hexdigest()