# Face Mask Detection Using Blockchain

This project integrates a Deep Learning model for face mask detection with an Ethereum-based blockchain (Ganache) to create a tamper-proof record of detection events.

## Project Structure

- backend/: Contains the smart contract build artifacts and the Python bridge script.
- blockchain/: Contains the Truffle configuration and Solidity smart contracts.
- core/: Dedicated to AI model storage and core detection logic.
- notebooks/: Contains the original Jupyter Notebooks for data preprocessing and model training.
- static/: Stores captured images and detection results.

## Prerequisites

- Python 3.8+
- Node.js and NPM
- Truffle Suite (npm install -g truffle)
- Ganache (Desktop UI version)
- MetaMask (Browser extension)

## Setup Instructions

1. Blockchain Setup:
   - Open Ganache and start a New Workspace or Quickstart.
   - Navigate to the blockchain/ directory.
   - Run 'truffle compile' to build the smart contracts.
   - Run 'truffle migrate --reset' to deploy the contract.

2. Environment Configuration:
   - Copy the deployed contract address from the terminal.
   - Update the .env file in the root directory with the GANACHE_URL and CONTRACT_ADDRESS.

3. Python Integration:
   - Install dependencies: 'pip install -r requirements.txt'
   - Open notebooks/FaceMask.ipynb to run the detection system.

## How it Works

1. The AI model processes the video feed to detect faces and classify mask usage.
2. For every detection, an image hash is generated.
3. The detection result (Camera ID, Status, and Image Hash) is sent to the Smart Contract.
4. The transaction is signed and recorded on the local Ganache blockchain, ensuring the data cannot be altered.
