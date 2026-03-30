const express = require('express');
const app = express();

app.use(express.json());

let blockchain = [];

app.post('/store', (req, res) => {
    const data = req.body;

    blockchain.push(data);

    console.log("Stored in blockchain:", data);

    res.json({ message: "Stored in blockchain" });
});

app.get('/data', (req, res) => {
    res.json(blockchain);
});

app.listen(3000, () => {
    console.log("Blockchain API running on port 3000");
});
