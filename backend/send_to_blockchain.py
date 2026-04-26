import json
import os
from web3 import Web3

# 1. Connect to Ganache
ganache_url = "http://127.0.0.1:7545"
web3 = Web3(Web3.HTTPProvider(ganache_url))

# 2. Your Contract Address
contract_address = "0xF210376a055B96a3922Ad13B4E72932F05aDF144"

# 3. Path to the JSON file you found
# This looks in the same folder as this script, then into 'build'
base_path = os.path.dirname(os.path.abspath(__file__))
abi_path = os.path.join(base_path, 'build', 'MaskDetection.json')

# Load the ABI from the JSON file
with open(abi_path, 'r') as f:
    artifact = json.load(f)
    contract_abi = artifact['abi'] # This extracts the ABI section automatically

# 4. Create Contract Instance
contract = web3.eth.contract(address=contract_address, abi=contract_abi)

def send_detection(camera_id, status, image_hash):
    """Sends face mask detection data to the blockchain"""
    try:
        # Get the first account from Ganache
        account = web3.eth.accounts[0]
        
        # Send transaction
        tx_hash = contract.functions.storeResult(
            camera_id, 
            status, 
            image_hash
        ).transact({'from': account})
        
        # Wait for confirmation
        receipt = web3.eth.wait_for_transaction_receipt(tx_hash)
        
        return {
            "status": "Success",
            "tx_hash": web3.to_hex(tx_hash),
            "block": receipt.blockNumber
        }
    except Exception as e:
        return {"status": "Error", "message": str(e)}