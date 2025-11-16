"""
web3_config.py
- Connects to Ganache RPC
- Loads contract ABI & deployed address from Truffle build artifact (build/contracts/DataBlock.json)
"""

import os
import json
from web3 import Web3, HTTPProvider

# Configuration via environment variables with sensible defaults
GANACHE_RPC = os.getenv("GANACHE_RPC", "http://127.0.0.1:7545")
BUILD_ARTIFACT = os.getenv("BUILD_ARTIFACT", "build/contracts/DataBlock.json")

# Connect to provider
w3 = Web3(HTTPProvider(GANACHE_RPC))
if not w3.isConnected():
    raise ConnectionError(f"Could not connect to Ganache RPC at {GANACHE_RPC}. Make sure Ganache is running.")

# Load the contract ABI and address from Truffle's artifact
if not os.path.exists(BUILD_ARTIFACT):
    raise FileNotFoundError(f"Truffle build artifact not found at {BUILD_ARTIFACT}. Run `truffle migrate --network development` first.")

with open(BUILD_ARTIFACT, 'r') as f:
    artifact = json.load(f)

abi = artifact.get('abi')
networks = artifact.get('networks', {})

# find deployed address for the current network id
network_id = str(w3.net.version)
deployed_address = None
if network_id in networks:
    deployed_address = networks[network_id].get('address')

# fallback: if only one network exists in artifact, use it (convenience)
if deployed_address is None and len(networks) == 1:
    deployed_address = list(networks.values())[0].get('address')

if deployed_address is None:
    raise ValueError(f"Contract address not found in {BUILD_ARTIFACT} for network id {network_id}. Check migrations output.")

contract = w3.eth.contract(address=deployed_address, abi=abi)

# Configure signing account
# Preferred approach: set PRIVATE_KEY and ACCOUNT_ADDRESS as env vars.
PRIVATE_KEY = os.getenv("PRIVATE_KEY")  # hex string, without 0x or with 0x
ACCOUNT_ADDRESS = os.getenv("ACCOUNT_ADDRESS")  # checksummed address

if PRIVATE_KEY:
    # ensure 0x prefix
    if not PRIVATE_KEY.startswith("0x"):
        PRIVATE_KEY = "0x" + PRIVATE_KEY
    acct = w3.eth.account.from_key(PRIVATE_KEY)
    # ensure address matches if provided
    if ACCOUNT_ADDRESS and Web3.toChecksumAddress(ACCOUNT_ADDRESS) != acct.address:
        raise ValueError("Provided ACCOUNT_ADDRESS does not match PRIVATE_KEY derived address.")
    ACCOUNT_ADDRESS = acct.address
else:
    # fallback to using the first unlocked account from Ganache
    accounts = w3.eth.accounts
    if not accounts:
        raise ValueError("No accounts returned from Ganache and no PRIVATE_KEY provided.")
    ACCOUNT_ADDRESS = accounts[0]
    acct = None

print(f"Connected to Ganache @ {GANACHE_RPC}")
print(f"Using contract at {deployed_address}")
print(f"Using account {ACCOUNT_ADDRESS} (private key provided: {'yes' if PRIVATE_KEY else 'no'})")
