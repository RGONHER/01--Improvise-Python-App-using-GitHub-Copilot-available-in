import os
import base64
import hashlib
from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

# Pydantic model for text input
class TextInput(BaseModel):
    """Model for receiving text data."""
    text: str

def generate(): return base64.b64encode(os.urandom(64)).decode('utf-8')

@app.get('/')
def welcome():
    """
    Welcome endpoint for RGONHER.
    
    Returns:
        dict: A welcome message greeting RGONHER.
    """
    return {'message': 'Welcome to RGONHER!'}

@app.post('/token')
def token():
    return {'token': generate()}

@app.post('/checksum')
def checksum(input_data: TextInput):
    """
    Calculate the SHA256 checksum of the provided text.
    
    This endpoint receives a text string, computes its SHA256 hash,
    and returns the checksum in hexadecimal format.
    
    Args:
        input_data (TextInput): Object containing the text field with the string to hash.
    
    Returns:
        dict: A dictionary containing the computed checksum under the 'checksum' key.
    """
    text_checksum = hashlib.sha256(input_data.text.encode()).hexdigest()
    return {'checksum': text_checksum}

                                                               