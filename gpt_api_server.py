#!/usr/bin/env python3
"""
Simple API server for ChatGPT GPT to access Google Drive files.
This server provides endpoints that match the function definitions.
"""

from flask import Flask, request, jsonify
from google_drive_reader import GoogleDriveReader
import os
import logging
import base64
import json

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

def get_service_account_credentials():
    """Get service account credentials from environment or file."""
    # Check for base64 encoded credentials (Heroku)
    base64_creds = os.environ.get('GOOGLE_SERVICE_ACCOUNT_BASE64')
    if base64_creds:
        try:
            json_content = base64.b64decode(base64_creds).decode('utf-8')
            return json_content
        except Exception as e:
            logger.error(f"Failed to decode base64 credentials: {e}")
            return None
    
    # Check for JSON string in environment
    json_creds = os.environ.get('GOOGLE_SERVICE_ACCOUNT_JSON')
    if json_creds:
        return json_creds
    
    # Fall back to file (local development)
    if os.path.exists("service-account.json"):
        return None  # Will use file path
    
    return None

# Initialize Google Drive reader
try:
    credentials = get_service_account_credentials()
    if credentials:
        # Use JSON string (production)
        reader = GoogleDriveReader(service_account_json=credentials)
        logger.info("Google Drive reader initialized with environment credentials")
    else:
        # Use file (local development)
        reader = GoogleDriveReader("service-account.json")
        logger.info("Google Drive reader initialized with file credentials")
except Exception as e:
    logger.error(f"Failed to initialize Google Drive reader: {e}")
    reader = None


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "drive_connected": reader is not None})


@app.route('/list_files', methods=['POST'])
def list_files():
    """List files from Google Drive."""
    if not reader:
        return jsonify({"error": "Google Drive reader not initialized"}), 500
    
    try:
        data = request.get_json()
        folder_id = data.get('folder_id')
        query = data.get('query')
        limit = data.get('limit', 50)
        
        files = reader.list_files(folder_id=folder_id, query=query)
        
        # Apply limit
        files = files[:limit]
        
        # Format response
        result = []
        for file in files:
            result.append({
                "id": file['id'],
                "name": file['name'],
                "type": file.get('mimeType', 'unknown'),
                "size": file.get('size', 'unknown'),
                "modified": file.get('modifiedTime', 'unknown')
            })
        
        return jsonify({
            "success": True,
            "files": result,
            "total_found": len(result)
        })
        
    except Exception as e:
        logger.error(f"Error listing files: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/search_files', methods=['POST'])
def search_files():
    """Search for files in Google Drive."""
    if not reader:
        return jsonify({"error": "Google Drive reader not initialized"}), 500
    
    try:
        data = request.get_json()
        query = data.get('query')
        file_type = data.get('file_type')
        limit = data.get('limit', 20)
        
        if not query:
            return jsonify({"error": "Query parameter is required"}), 400
        
        files = reader.search_files(query=query, file_type=file_type)
        
        # Apply limit
        files = files[:limit]
        
        # Format response
        result = []
        for file in files:
            result.append({
                "id": file['id'],
                "name": file['name'],
                "type": file.get('mimeType', 'unknown'),
                "size": file.get('size', 'unknown'),
                "modified": file.get('modifiedTime', 'unknown')
            })
        
        return jsonify({
            "success": True,
            "files": result,
            "total_found": len(result)
        })
        
    except Exception as e:
        logger.error(f"Error searching files: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/read_file', methods=['POST'])
def read_file():
    """Read content of a specific file."""
    if not reader:
        return jsonify({"error": "Google Drive reader not initialized"}), 500
    
    try:
        data = request.get_json()
        file_id = data.get('file_id')
        max_length = data.get('max_length', 10000)
        
        if not file_id:
            return jsonify({"error": "File ID is required"}), 400
        
        # Get file info first
        file_info = reader.get_file_info(file_id)
        
        # Read file content
        content = reader.read_file(file_id)
        
        # Truncate if needed
        if len(content) > max_length:
            content = content[:max_length] + "... [truncated]"
        
        return jsonify({
            "success": True,
            "file_info": {
                "id": file_info['id'],
                "name": file_info['name'],
                "type": file_info.get('mimeType', 'unknown'),
                "size": file_info.get('size', 'unknown'),
                "modified": file_info.get('modifiedTime', 'unknown')
            },
            "content": content,
            "content_length": len(content)
        })
        
    except Exception as e:
        logger.error(f"Error reading file: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/file_info', methods=['POST'])
def file_info():
    """Get detailed information about a file."""
    if not reader:
        return jsonify({"error": "Google Drive reader not initialized"}), 500
    
    try:
        data = request.get_json()
        file_id = data.get('file_id')
        
        if not file_id:
            return jsonify({"error": "File ID is required"}), 400
        
        file_info = reader.get_file_info(file_id)
        
        return jsonify({
            "success": True,
            "file_info": {
                "id": file_info['id'],
                "name": file_info['name'],
                "type": file_info.get('mimeType', 'unknown'),
                "size": file_info.get('size', 'unknown'),
                "created": file_info.get('createdTime', 'unknown'),
                "modified": file_info.get('modifiedTime', 'unknown'),
                "web_link": file_info.get('webViewLink', 'unknown')
            }
        })
        
    except Exception as e:
        logger.error(f"Error getting file info: {e}")
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    # Get port from environment (Heroku) or use default
    port = int(os.environ.get('PORT', 8080))
    
    print("Starting Google Drive API server...")
    print(f"Server will be available at: http://localhost:{port}")
    print(f"Health check: http://localhost:{port}/health")
    
    app.run(host='0.0.0.0', port=port, debug=False)
