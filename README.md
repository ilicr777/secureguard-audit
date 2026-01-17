# SecureGuard Audit Tool 🔒

**SecureGuard** is a lightweight, Python-based security auditing tool designed to perform passive reconnaissance on web applications. It analyzes HTTP security headers and SSL configurations to identify common misconfigurations based on OWASP recommendations.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Security](https://img.shields.io/badge/Focus-Cybersecurity-red?style=for-the-badge&logo=kali-linux)

## 🚀 Features

- **Security Headers Analysis**: Checks for the presence of critical headers:
  - `Strict-Transport-Security` (HSTS)
  - `X-Frame-Options`
  - `Content-Security-Policy` (CSP)
  - `X-Content-Type-Options`
- **SSL/TLS Verification**: Validates the presence and basic integrity of the SSL certificate.
- **Scoring System**: Provides a quick security score (0-6) based on implemented headers.

## 🛠️ Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/secureguard-audit.git](https://github.com/YOUR_USERNAME/secureguard-audit.git)