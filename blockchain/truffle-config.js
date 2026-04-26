const path = require("path");

module.exports = {
  // This tells Truffle where to put the compiled "ABI" (the contract's interface)
  // We point it to backend so your Python scripts can find it easily later.
  contracts_build_directory: path.join(__dirname, "../backend/build"),

  networks: {
    // This is the default setup for Ganache
    development: {
      host: "127.0.0.1",     // Localhost
      port: 7545,            // Standard Ganache UI port
      network_id: "*",       // Match any network id
    },
  },

  // Configure the compiler version to match your Smart Contract
  compilers: {
    solc: {
      version: "0.8.0",      // Fetch exact version from solc-bin
      settings: {
        optimizer: {
          enabled: true,
          runs: 200
        }
      }
    }
  },

  // This ensures Truffle doesn't get confused by hidden system files
  db: {
    enabled: false
  }
};