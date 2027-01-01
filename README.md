Python Hash Chain | Blockchain Internship

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python"/>
  <img src="https://img.shields.io/badge/Blockchain-SHA--256-purple"/>
  <img src="https://img.shields.io/badge/EdBytes-Task%2002-orange"/>
</p>📌 Project Overview

This project implements a Tamper-Evident Hash Chain using Python as part of the EdBytes Blockchain Virtual Internship.

It demonstrates how SHA-256 cryptographic hashing connects multiple fictional parcel custody records and helps identify unauthorized data modifications.

🎯 Key Objectives

- Implement SHA-256 hashing.
- Create and link five blocks.
- Maintain previous hash references.
- Verify blockchain integrity.
- Detect record modifications through tamper testing.

⚙️ Technologies Used

- Python 3
- hashlib
- JSON
- GitHub

🔄 Implementation

1. Generate SHA-256 hashes for parcel records.
2. Create five blocks containing fictional parcel information.
3. Link each block using the previous block's hash.
4. Verify the original chain.
5. Modify one record and perform tamper detection.

🧪 Testing Results

Test| Result
SHA-256 generation| Passed
Five-block creation| Passed
Original chain verification| Valid
Modified record detection| Invalid

📂 Project Files

- "Hash_chain.py" – Main Python implementation
- "custody-log.csv" – Fictional parcel records
