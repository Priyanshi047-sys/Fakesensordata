const express = require('express');
const crypto = require('crypto');

const app = express();
app.use(express.json());

let blockchain = [];

// 🔐 Hash function
function calculateHash(index, timestamp, data, previousHash) {
    return crypto
        .createHash('sha256')
        .update(index + timestamp + JSON.stringify(data) + previousHash)
        .digest('hex');
}

// 🧱 Create Genesis Block
function createGenesisBlock() {
    return {
        index: 0,
        timestamp: Date.now(),
        data: "Genesis Block",
        previousHash: "0",
        hash: "0"
    };
}

// Initialize blockchain
blockchain.push(createGenesisBlock());

// 📥 Add new block
app.post('/store', (req, res) => {
    const data = req.body;

    const previousBlock = blockchain[blockchain.length - 1];

    const newBlock = {
        index: blockchain.length,
        timestamp: Date.now(),
        data: data,
        previousHash: previousBlock.hash
    };

    newBlock.hash = calculateHash(
        newBlock.index,
        newBlock.timestamp,
        newBlock.data,
        newBlock.previousHash
    );

    blockchain.push(newBlock);

    console.log("New Block Added:", newBlock);

    res.json({ message: "Block added", block: newBlock });
});

// 📤 Get blockchain
app.get('/data', (req, res) => {
    res.json(blockchain);
});

app.listen(3000, () => {
    console.log("Blockchain API running on port 3000");
});
