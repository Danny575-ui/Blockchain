// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract DataBlock {
    struct BlockEntry {
        uint256 id;
        string dataHash;
        uint256 timestamp;
        address sender;
    }

    BlockEntry[] public blocks;

    event BlockStored(uint256 indexed id, string dataHash, uint256 timestamp, address indexed sender);

    constructor() {
        // create genesis block
        blocks.push(BlockEntry({
            id: 0,
            dataHash: "GENESIS",
            timestamp: block.timestamp,
            sender: msg.sender
        }));
        emit BlockStored(0, "GENESIS", block.timestamp, msg.sender);
    }

    function storeHash(string memory dataHash) public returns (uint256) {
        uint256 newId = blocks.length;
        blocks.push(BlockEntry({
            id: newId,
            dataHash: dataHash,
            timestamp: block.timestamp,
            sender: msg.sender
        }));
        emit BlockStored(newId, dataHash, block.timestamp, msg.sender);
        return newId;
    }

    function getBlockCount() public view returns (uint256) {
        return blocks.length;
    }

    // return components of a block by index
    function getBlock(uint256 index) public view returns (uint256 id, string memory dataHash, uint256 timestamp, address sender) {
        require(index < blocks.length, "index out of range");
        BlockEntry storage b = blocks[index];
        return (b.id, b.dataHash, b.timestamp, b.sender);
    }
}
