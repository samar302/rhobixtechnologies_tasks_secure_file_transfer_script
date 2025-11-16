# 🔐 Secure File Transfer Application  
End-to-End Encrypted File Transfer with Access Control & Audit Logging  

A Python-based E2EE (End-to-End Encrypted) file transfer system that ensures:

- ✔ Confidentiality (AES-256 + RSA-4096 Hybrid Encryption)  
- ✔ Integrity (Digital Signatures + Hashing)  
- ✔ Authentication & Access Control  
- ✔ Server-side Audit Logging  
- ✔ Easy One-Step Key Registration  

---

## 📦 Features

### 🔑 Security
- RSA-4096 asymmetric encryption  
- AES-256 symmetric encryption for file payloads  
- Digital signatures using SHA-256  
- Only intended recipient can decrypt files  
- Zero-trust design → server never sees plaintext  

### 🛡 Server Features
- Store encrypted files  
- Maintain audit logs  
- Validate upload/download requests  
- Public key registry in SQLite database  

### 🖥 Client Features
- Upload encrypted files  
- Download + decrypt files  
- Automatic key loading  
- Automatic AES key wrapping  


