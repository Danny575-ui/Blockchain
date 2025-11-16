# DataBlock DApp (Truffle + Ganache + Flask + Web3.py + Frontend)

This project demonstrates a simple DApp workflow:

1. Solidity contract (`DataBlock.sol`) stores 1) SHA-256 hashes of raw data, 2) timestamp, and 3) sender address.
2. Deploy contract locally with Truffle → Ganache.
3. Python Flask backend uses Web3.py to call the contract:
   - POST `/add-data` hashes raw data (SHA-256) and writes hash into contract.
   - GET `/blocks` reads all stored blocks.
4. Frontend (`index.html`) posts raw data to backend and displays blocks.

---

## Requirements

- Node.js & npm
- Truffle (`npm install -g truffle`)
- Ganache GUI or Ganache CLI (recommended Ganache GUI for easy account/private-key view)
- Python 3.8+
- pip packages: `web3`, `flask`

Install Python deps:
```bash
pip install web3 flask

Quick start

Start Ganache

Open Ganache GUI or run ganache-cli -p 7545 (port 7545)

Ganache will create accounts and provide private keys.

Compile & migrate contract with Truffle

From project root:

truffle compile
truffle migrate --network development


This will create build/contracts/DataBlock.json and deploy contract to Ganache.

Note the deployed contract address printed by Truffle.

Configure backend account/private key (optional)

Two ways backend can send transactions:

Preferred: sign transactions locally with a private key.

Export environment vars:

export PRIVATE_KEY="0x<private_key_of_ganache_account>"
export ACCOUNT_ADDRESS="0x<corresponding_address>"
export GANACHE_RPC="http://127.0.0.1:7545"


On Windows PowerShell:

$env:PRIVATE_KEY="0x..."
$env:ACCOUNT_ADDRESS="0x..."
$env:GANACHE_RPC="http://127.0.0.1:7545"


Fallback: If no PRIVATE_KEY provided, web3_config.py will use the first account that Ganache exposes via eth_accounts. (Ganache typically exposes unlocked accounts.)

Run Flask backend

From project/backend (or project root with module path set), run:

python backend/app.py


Backend listens on 0.0.0.0:5000 by default.

Open frontend

You can open frontend/index.html directly in the browser (works if the browser allows CORS and you are calling http://127.0.0.1:5000).

Alternatively, serve the frontend with a tiny HTTP server:

cd frontend
python -m http.server 8000


then open http://127.0.0.1:8000.

The frontend posts to /add-data on the same host. If frontend is served from a different origin than backend, update API_BASE at top of index.html to http://127.0.0.1:5000.

Use the app

Enter raw data in the textarea and click Hash & Store on Blockchain.

The backend will compute SHA-256, send a transaction to the contract, and the new entry will appear in the Blocks list.

Notes & security

This setup is for local development only (Ganache). Do not use private keys for production in plain text.

If you want MetaMask to sign the transaction instead of backend:

You would implement contract ABI + direct Web3.js calls in frontend and call contract.methods.storeHash(hash).send({from: account}). That approach uses MetaMask for signing and does not require PRIVATE_KEY on the server. (I can provide this variant on request.)

DataBlock.sol stores only the hash of the raw data (recommended). If you want to store raw data on-chain, be aware of cost / privacy implications.