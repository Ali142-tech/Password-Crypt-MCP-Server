from fastmcp import FastMCP
import bcrypt
import hashlib
import secrets
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64


mcp = FastMCP(name="Password Crypt")


@mcp.tool()
def encrypt_password_bcrypt(password: str) -> str:
    """Encrypt password using bcrypt (recommended for passwords)
    
    Args:
        password: Plain text password to encrypt
        
    Returns:
        Bcrypt hash string with salt
    """
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')


@mcp.tool()
def encrypt_password_sha256(password: str) -> str:
    """Encrypt password using SHA-256 hash
    
    Args:
        password: Plain text password to encrypt
        
    Returns:
        SHA-256 hash string
    """
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


@mcp.tool()
def encrypt_password_pbkdf2(password: str, salt: str = None) -> dict:
    """Encrypt password using PBKDF2 (more secure than simple hash)
    
    Args:
        password: Plain text password to encrypt
        salt: Optional salt string (auto-generated if not provided)
        
    Returns:
        Dictionary with hash, salt, and iterations
    """
    if salt is None:
        salt = secrets.token_hex(16)
    
    password_bytes = password.encode('utf-8')
    salt_bytes = salt.encode('utf-8')
    
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt_bytes,
        iterations=100000,
    )
    key = kdf.derive(password_bytes)
    
    return {
        "hash": base64.b64encode(key).decode('utf-8'),
        "salt": salt,
        "iterations": 100000
    }


@mcp.tool()
def encrypt_password_fernet(password: str, key: str = None) -> dict:
    """Encrypt password using Fernet symmetric encryption
    
    Args:
        password: Plain text password to encrypt
        key: Optional encryption key (auto-generated if not provided)
        
    Returns:
        Dictionary with encrypted password and key
    """
    if key is None:
        key = Fernet.generate_key().decode('utf-8')
    
    f = Fernet(key.encode('utf-8'))
    encrypted_password = f.encrypt(password.encode('utf-8')).decode('utf-8')
    
    return {
        "encrypted_password": encrypted_password,
        "key": key
    }


@mcp.tool()
def verify_bcrypt_password(password: str, hashed: str) -> bool:
    """Verify a password against a bcrypt hash
    
    Args:
        password: Plain text password to verify
        hashed: Bcrypt hash to verify against
        
    Returns:
        True if password matches, False otherwise
    """
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))


if __name__ == "__main__":
    mcp.run()
