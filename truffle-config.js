/**
 * Simple Truffle config to connect to Ganache on localhost:7545
 */
module.exports = {
  networks: {
    development: {
      host: "127.0.0.1",
      port: 7545,
      network_id: "*", // match any network id
      gas: 6721975,
      gasPrice: 20000000000
    }
  },
  // Use Solidity ^0.8.0 (matches contract)
  compilers: {
    solc: {
      version: "0.8.19" // or any 0.8.x you have installed
    }
  },
  // directory where build artifacts will be written
  contracts_build_directory: "./build/contracts"
};
