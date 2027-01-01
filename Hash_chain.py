

import hashlib
import json
import copy

# SHA-256 Hash Function
def sha256_hex(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# Build Hash Chain
def build_chain(records):
    chain = []
    previous_hash = "0"

    for record in records:
        block_data = json.dumps(record, sort_keys=True)
        block_hash = sha256_hex(block_data + previous_hash)

        block = {
            "data": record.copy(),
            "previous_hash": previous_hash,
            "hash": block_hash
        }

        chain.append(block)
        previous_hash = block_hash

    return chain


# Verify Hash Chain
def verify_chain(chain):
    previous_hash = "0"

    for index, block in enumerate(chain):
        if block["previous_hash"] != previous_hash:
            print(f"Block {index + 1}: INVALID - Previous hash mismatch")
            return False

        block_data = json.dumps(block["data"], sort_keys=True)
        calculated_hash = sha256_hex(block_data + previous_hash)

        if calculated_hash != block["hash"]:
            print(f"Block {index + 1}: INVALID - Data changed")
            return False

        previous_hash = block["hash"]

    print("Blockchain is VALID")
    return True


# Five Fictional Parcel Records
records = [
    {"parcel_id": "P001", "hub": "Chennai"},
    {"parcel_id": "P002", "hub": "Madurai"},
    {"parcel_id": "P003", "hub": "Dindigul"},
    {"parcel_id": "P004", "hub": "Coimbatore"},
    {"parcel_id": "P005", "hub": "Salem"}
]

# Build and Display Chain
chain = build_chain(records)

print("ORIGINAL BLOCKCHAIN")
for i, block in enumerate(chain):
    print(f"\nBlock {i + 1}")
    print("Data:", block["data"])
    print("Previous Hash:", block["previous_hash"])
    print("Hash:", block["hash"])

print("\nCHAIN VERIFICATION")
verify_chain(chain)

# Tamper Test
tampered_chain = copy.deepcopy(chain)
tampered_chain[2]["data"]["hub"] = "Trichy"

print("\nTAMPER TEST")
verify_chain(tampered_chain)
