
import hashlib

class Block:
    def __init__(self, data, previous_hash):
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        content = self.data + self.previous_hash
        return hashlib.sha256(content.encode()).hexdigest()


# Creating Blockchain
block1 = Block("First Block", "0")
block2 = Block("Second Block", block1.hash)
block3 = Block("Third Block", block2.hash)

# Displaying Hash Values
print("Block 1 Hash:", block1.hash)
print("Block 2 Hash:", block2.hash)
print("Block 3 Hash:", block3.hash)
