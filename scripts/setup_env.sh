#!/bin/bash

# Ensure we are in the project root
if [ ! -f "requirements.txt" ]; then
    echo "Error: Please run this script from the project root."
    exit 1
fi

# 1. Create .env from template if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "[!] Action Required: Open .env and fill in your secrets."
else
    echo ".env already exists. Skipping creation."
fi

# 2. Generate a fresh Encryption Key (for demo purposes)
# This uses Python's cryptography library to generate a safe key
if grep -q "your_aes_256_key_here" .env; then
    echo "Generating a secure encryption key..."
    NEW_KEY=$(python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())")
    # Use sed to replace the placeholder with the actual key
    sed -i "s|your_aes_256_key_here_usually_base64|$NEW_KEY|g" .env
    echo "Done. A fresh key has been injected into your .env file."
fi

echo "Environment setup complete."