// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract CertificateRegistry {
    struct Certificate {
        string studentName;
        string courseName;
        string institution;
        string certId;
        bytes32 certHash;
        uint256 issuedAt;
    }

    mapping(string => Certificate) public certificates;

    event CertificateIssued(string certId, string studentName, string courseName, string institution, uint256 issuedAt);

    function issueCertificate(
        string memory certId,
        string memory studentName,
        string memory courseName,
        string memory institution,
        string memory certData
    ) public {
        require(certificates[certId].issuedAt == 0, "Certificate already issued.");
        bytes32 certHash = keccak256(abi.encodePacked(certData));
        certificates[certId] = Certificate(
            studentName,
            courseName,
            institution,
            certId,
            certHash,
            block.timestamp
        );
        emit CertificateIssued(certId, studentName, courseName, institution, block.timestamp);
    }

    function verifyCertificate(string memory certId, string memory certData) public view returns (bool) {
        Certificate memory cert = certificates[certId];
        if (cert
