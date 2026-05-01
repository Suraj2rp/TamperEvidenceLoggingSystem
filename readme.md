# 🔐 Tamper-Evident Logging System

A secure logging system that ensures **log integrity** using cryptographic hash chaining.  
Any modification, deletion, or reordering of logs is **immediately detectable**.


## 📌 Overview

In many systems, logs are critical for auditing and forensic analysis. However, traditional logs can be modified or deleted by attackers.

This project implements a **tamper-evident logging mechanism** where each log entry is cryptographically linked to the previous one using **SHA-256 hashing**.

If any log entry is altered, the chain breaks — making tampering easy to detect.


## 🚀 Features

- ✅ Append-only logging system  
- 🔗 Hash chaining between log entries  
- 🔍 Detects:
  - Log modification  
  - Log deletion  
  - Log reordering  
- ⚡ Efficient verification of log integrity  
- 📁 JSON-based storage for simplicity  


## 🧠 How It Works

Each log entry contains:

- Timestamp  
- Event type  
- Description  
- Previous hash  
- Current hash  

### 🔗 Hash Generation
 
 H(n) = SHA256(Data + Previous_Hash)

 
This creates a chain:

Log1 → Log2 → Log3 → ... → LogN



If any log is modified:

- Its hash changes  
- All subsequent hashes become invalid  
- Tampering is detected  



## 🏗️ Project Structure
tamper-logging/
│── main.py # CLI interface
│── log_manager.py # Core logging logic
│── hash_utils.py # Hash generation
│── logs.json # Stored logs


## ⚙️ Installation & Setup

1. Clone the repository:
git clone https://github.com/Suraj2rp/tamper-logging.git

cd tamper-logging


2. Run the program:
python main.py


## 🧪 Usage

### ➤ Add Log Entry

- Enter event type and description  
- Log will be securely added  

### ➤ Verify Logs

- System checks entire chain  
- Detects any tampering  


## 📊 Example Output

Log added successfully!

Verifying logs...
All logs are secure.


### 🚨 Tampering Case
Tampering detected at log index 2

## 🔐 Security Concepts Used
- Cryptographic Hashing (SHA-256)  
- Data Integrity Verification  
- Hash Chaining (Blockchain-like concept)  

## ⚠️ Limitations
- Does not prevent log deletion at file level  
- No encryption (only integrity protection)  
- Local storage only  


## 🚀 Future Improvements
- Digital signatures (RSA/ECDSA)  
- Remote secure logging server  
- Blockchain-based logging  
- Real-time alert system  


## 📚 References
- William Stallings, *Cryptography and Network Security*  
- Python hashlib documentation  
- OWASP Secure Coding Practices  

## 👨‍💻 Author

Suraj Prajapati  


## ⭐ License

This project is for educational purposes.