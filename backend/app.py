"""
Flask backend:
- POST /add-data   -> body JSON { "data": "<raw data>" }
- GET  /blocks     -> returns JSON list of blocks
"""

import os
import time
import json
import hashlib
from flask import Flask, request, jsonify
from web3 import Web3
from web3_config import w3, contract, ACCOUNT_ADDRESS, PRIVATE_KEY

app = Flask(__name__)

def sha256_hex(s: str) -> str:
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def read_block(index: int):
    tup = contract.functions.getBlock(index).call()
    
    return {
        "id": int(tup[0]),
        "dataHash": tup[1],
        "timestamp": int(tup[2]),
        "sender": tup[3]
    }

@app.route("/blocks", methods=["GET"])
def get_blocks():
    try:
        count = contract.functions.getBlockCount().call()
        blocks = []
        for i in range(count):
            blocks.append(read_block(i))
        return jsonify({"success": True, "blocks": blocks}), 200
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/add-data", methods=["POST"])
def add_data():
    req = request.get_json()
    if not req or "data" not in req:
        return jsonify({"success": False, "error": "missing 'data' in JSON body"}), 400

    raw = req["data"]
    data_hash = sha256_hex(raw)

    try:
        
        nonce = w3.eth.get_transaction_count(ACCOUNT_ADDRESS)
        txn = contract.functions.storeHash(data_hash).buildTransaction({
            "from": ACCOUNT_ADDRESS,
            "nonce": nonce,
            "gas": 300000,
            "gasPrice": w3.eth.gas_price
        })

        if PRIVATE_KEY:
            
            signed = w3.eth.account.sign_transaction(txn, private_key=PRIVATE_KEY)
            tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
        else:
            
            tx_hash = w3.eth.send_transaction(txn)

        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=120)
        
        count = contract.functions.getBlockCount().call()
        new_block = read_block(count - 1)

        return jsonify({
            "success": True,
            "txHash": tx_hash.hex() if isinstance(tx_hash, bytes) else str(tx_hash),
            "block": new_block,
            "dataHash": data_hash
        }), 200

    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
   
    port = int(os.getenv("FLASK_PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
