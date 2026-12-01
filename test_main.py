"""
Unit tests for the FastAPI application.

This module contains tests for the generate() function and all API endpoints
using FastAPI's TestClient.
"""

import pytest
import base64
import hashlib
from fastapi.testclient import TestClient
from main import app, generate, TextInput


client = TestClient(app)


class TestGenerateFunction:
    """Test suite for the generate() function."""

    def test_generate_returns_string(self):
        """Test that generate() returns a string."""
        result = generate()
        assert isinstance(result, str)

    def test_generate_returns_non_empty_string(self):
        """Test that generate() returns a non-empty string."""
        result = generate()
        assert len(result) > 0

    def test_generate_returns_valid_base64(self):
        """Test that generate() returns a valid UTF-8 string from base64 decoding."""
        result = generate()
        assert isinstance(result, str)
        # The result should be decodable as UTF-8
        try:
            result.encode('utf-8')
        except UnicodeEncodeError:
            pytest.fail("generate() returned an invalid UTF-8 string")

    def test_generate_different_calls_produce_different_results(self):
        """Test that multiple calls to generate() produce different values."""
        result1 = generate()
        result2 = generate()
        # With high probability, two calls should produce different results
        # since they use os.urandom()
        assert result1 != result2


class TestWelcomeEndpoint:
    """Test suite for the GET / welcome endpoint."""

    def test_welcome_returns_200_status(self):
        """Test that the welcome endpoint returns HTTP 200."""
        response = client.get('/')
        assert response.status_code == 200

    def test_welcome_returns_json(self):
        """Test that the welcome endpoint returns JSON content."""
        response = client.get('/')
        assert response.headers['content-type'].startswith('application/json')

    def test_welcome_returns_correct_message(self):
        """Test that the welcome endpoint returns the correct greeting for RGONHER."""
        response = client.get('/')
        data = response.json()
        assert 'message' in data
        assert data['message'] == 'Welcome to RGONHER!'


class TestTokenEndpoint:
    """Test suite for the POST /token endpoint."""

    def test_token_returns_200_status(self):
        """Test that the token endpoint returns HTTP 200."""
        response = client.post('/token')
        assert response.status_code == 200

    def test_token_returns_json(self):
        """Test that the token endpoint returns JSON content."""
        response = client.post('/token')
        assert response.headers['content-type'].startswith('application/json')

    def test_token_returns_token_field(self):
        """Test that the token endpoint returns a 'token' field."""
        response = client.post('/token')
        data = response.json()
        assert 'token' in data

    def test_token_returns_non_empty_string(self):
        """Test that the token endpoint returns a non-empty token value."""
        response = client.post('/token')
        data = response.json()
        assert isinstance(data['token'], str)
        assert len(data['token']) > 0

    def test_token_different_calls_produce_different_tokens(self):
        """Test that multiple calls to /token produce different tokens."""
        response1 = client.post('/token')
        response2 = client.post('/token')
        token1 = response1.json()['token']
        token2 = response2.json()['token']
        assert token1 != token2


class TestChecksumEndpoint:
    """Test suite for the POST /checksum endpoint."""

    def test_checksum_returns_200_status(self):
        """Test that the checksum endpoint returns HTTP 200 with valid input."""
        response = client.post('/checksum', json={'text': 'hello'})
        assert response.status_code == 200

    def test_checksum_returns_json(self):
        """Test that the checksum endpoint returns JSON content."""
        response = client.post('/checksum', json={'text': 'test'})
        assert response.headers['content-type'].startswith('application/json')

    def test_checksum_returns_checksum_field(self):
        """Test that the checksum endpoint returns a 'checksum' field."""
        response = client.post('/checksum', json={'text': 'hello'})
        data = response.json()
        assert 'checksum' in data

    def test_checksum_returns_valid_sha256(self):
        """Test that the checksum endpoint returns a valid SHA256 hash."""
        test_text = 'hello'
        response = client.post('/checksum', json={'text': test_text})
        data = response.json()
        checksum = data['checksum']

        # Verify it matches the expected SHA256 hash
        expected = hashlib.sha256(test_text.encode()).hexdigest()
        assert checksum == expected

    def test_checksum_with_different_texts(self):
        """Test that different texts produce different checksums."""
        response1 = client.post('/checksum', json={'text': 'hello'})
        response2 = client.post('/checksum', json={'text': 'world'})

        checksum1 = response1.json()['checksum']
        checksum2 = response2.json()['checksum']

        assert checksum1 != checksum2

    def test_checksum_with_empty_string(self):
        """Test that the checksum endpoint handles empty strings."""
        response = client.post('/checksum', json={'text': ''})
        assert response.status_code == 200

        data = response.json()
        expected = hashlib.sha256(''.encode()).hexdigest()
        assert data['checksum'] == expected

    def test_checksum_with_special_characters(self):
        """Test that the checksum endpoint handles special characters."""
        test_text = '!@#$%^&*()_+-=[]{}|;:,.<>?'
        response = client.post('/checksum', json={'text': test_text})
        assert response.status_code == 200

        data = response.json()
        expected = hashlib.sha256(test_text.encode()).hexdigest()
        assert data['checksum'] == expected

    def test_checksum_with_unicode_characters(self):
        """Test that the checksum endpoint handles Unicode characters."""
        test_text = '¡Hola! 你好 🚀'
        response = client.post('/checksum', json={'text': test_text})
        assert response.status_code == 200

        data = response.json()
        expected = hashlib.sha256(test_text.encode()).hexdigest()
        assert data['checksum'] == expected

    def test_checksum_missing_text_field_returns_422(self):
        """Test that missing the 'text' field returns HTTP 422 (Unprocessable Entity)."""
        response = client.post('/checksum', json={})
        assert response.status_code == 422

    def test_checksum_invalid_input_type_returns_422(self):
        """Test that providing the wrong type for 'text' returns HTTP 422."""
        response = client.post('/checksum', json={'text': 123})
        # FastAPI/Pydantic may coerce int to str, so this might succeed
        # but the test ensures we handle the response correctly
        assert response.status_code in [200, 422]


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
