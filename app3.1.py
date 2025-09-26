import React, { useState } from 'react';
import { ethers } from 'ethers';

// Replace with your deployed contract address and ABI
const contractAddress = "YOUR_CONTRACT_ADDRESS_HERE";
const contractABI = [
  "function issueCertificate(string certId, string studentName, string courseName, string institution, string certData) public",
  "function verifyCertificate(string certId, string certData) public view returns (bool)",
  "function getCertificate(string certId) public view returns (string, string, string, string, uint256)"
];

function App() {
  const [account, setAccount] = useState(null);
  const [certId, setCertId] = useState("");
  const [studentName, setStudentName] = useState("");
  const [courseName, setCourseName] = useState("");
  const [institution, setInstitution] = useState("");
  const [certData, setCertData] = useState("");
  const [message, setMessage] = useState("");
  const [verificationResult, setVerificationResult] = useState(null);
  const [certificateDetails, setCertificateDetails] = useState(null);

  // Connect wallet
  async function connectWallet() {
    if(window.ethereum) {
      const accounts = await window.ethereum.request({ method: 'eth_requestAccounts' });
      setAccount(accounts[0]);
      setMessage("Wallet connected: " + accounts[0]);
    } else {
      setMessage("Please install MetaMask!");
    }
  }

  // Initialize contract
  function getContract() {
    const provider = new ethers.providers.Web3Provider(window.ethereum);
    const signer = provider.getSigner();
    return new ethers.Contract(contractAddress, contractABI, signer);
  }

  // Issue certificate
  async function issueCert() {
    try {
      const contract = getContract();
      const tx = await contract.issueCertificate(certId, studentName, courseName, institution, certData);
      setMessage("Transaction sent. Waiting for confirmation...");
      await tx.wait();
      setMessage("Certificate issued successfully!");
    } catch (err) {
      setMessage("Error: " + err.message);
    }
  }

  // Verify certificate
  async function verifyCert() {
    try {
      const contract = getContract();
      const isValid = await contract.verifyCertificate(certId, certData);
      setVerificationResult(isValid);

      if(isValid) {
        const cert = await contract.getCertificate(certId);
        setCertificateDetails({
          studentName: cert[0],
          courseName: cert[1],
          institution: cert[2],
          certId: cert[3],
          issuedAt: new Date(cert[4].toNumber() * 1000).toLocaleString()
        });
      } else {
        setCertificateDetails(null);
      }
    } catch (err) {
      setMessage("Error: " + err.message);
      setVerificationResult(null);
      setCertificateDetails(null);
    }
  }

  return (
    <div style={{ padding: 20, maxWidth: 600, margin: 'auto', fontFamily: 'Arial, sans-serif' }}>
      <h2>Blockchain Student Certificate System</h2>

      {!account && <button onClick={connectWallet}>Connect Wallet</button>}
      {account && <p>Connected Account: {account}</p>}

      <h3>Issue Certificate</h3>
      <input value={certId} onChange={e => setCertId(e.target.value)} placeholder="Certificate ID" /><br />
      <input value={studentName} onChange={e => setStudentName(e.target.value)} placeholder="Student Name" /><br />
      <input value={courseName} onChange={e => setCourseName(e.target.value)} placeholder="Course Name" /><br />
      <input value={institution} onChange={e => setInstitution(e.target.value)} placeholder="Institution" /><br />
      <textarea rows="3" value={certData} onChange={e => setCertData(e.target.value)} placeholder="Certificate Raw Data"></textarea><br />
      <button onClick={issueCert} disabled={!account}>Issue Certificate</button>

      <h3>Verify Certificate</h3>
      <input value={certId} onChange={e => setCertId(e.target.value)} placeholder="Certificate ID" /><br />
      <textarea rows="3" value={certData} onChange={e => setCertData(e.target.value)} placeholder="Certificate Raw Data for Verification"></textarea><br />
      <button onClick={verifyCert} disabled={!account}>Verify Certificate</button>

      {verificationResult !== null && (
        <div style={{ marginTop: 20 }}>
          {verificationResult ? (
            <div>
              <h4>Certificate Verified ✅</h4>
              <p>Student Name: {certificateDetails.studentName}</p>
              <p>Course: {certificateDetails.courseName}</p>
              <p>Institution: {certificateDetails.institution}</p>
              <p>Certificate ID: {certificateDetails.certId}</p>
              <p>Issued At: {certificateDetails.issuedAt}</p>
            </div>
          ) : (
            <h4>Certificate Invalid ❌</h4>
          )}
        </div>
      )}

      <p style={{ marginTop: 10, color: 'red' }}>{message}</p>
    </div>
  );
}

export default App;
