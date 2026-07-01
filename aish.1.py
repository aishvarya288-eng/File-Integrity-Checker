import hashlib
import json
import os

HASH_FILE = "hashes.json"

def calculate_hash(file_path):
    sha256 = hashlib.sha256()
    with open(file_path, "rb") as f:
        while True:
            data = f.read(4096)
            if not data:
                break
            sha256.update(data)
    return sha256.hexdigest()

def load_hashes():
    if os.path.exists(HASH_FILE):
        with open(HASH_FILE, "r") as f:
            return json.load(f)
    return {}

def save_hashes(hashes):
    with open(HASH_FILE, "w") as f:
        json.dump(hashes, f, indent=4)

def main():
    hashes = load_hashes()

    file_path = input("Enter file path: ")

    if not os.path.exists(file_path):
        print("File not found!")
        return

    current_hash = calculate_hash(file_path)

    if file_path not in hashes:
        hashes[file_path] = current_hash
        save_hashes(hashes)
        print("Hash stored successfully.")
    else:
        if hashes[file_path] == current_hash:
            print("File Integrity Verified. No changes detected.")
        else:
            print("WARNING! File has been modified.")
            print("Old Hash:", hashes[file_path])
            print("New Hash:", current_hash)

if __name__ == "__main__":
    main()
