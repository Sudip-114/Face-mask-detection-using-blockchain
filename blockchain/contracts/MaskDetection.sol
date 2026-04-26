// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract MaskDetection {
    struct Record {
        string cameraId;
        string status; // "Mask" or "No Mask"
        uint256 timestamp;
        string imageHash; // SHA256 of the image for proof
    }

    Record[] public history;

    function storeResult(string memory _camId, string memory _status, string memory _hash) public {
        history.push(Record(_camId, _status, block.timestamp, _hash));
    }

    function getHistoryCount() public view returns (uint256) {
        return history.length;
    }
}