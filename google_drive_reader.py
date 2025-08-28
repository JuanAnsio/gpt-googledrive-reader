#!/usr/bin/env python3
"""
Google Drive Reader Script for ChatGPT
A simple script to read and sync files from Google Drive using a service account.
"""

import json
import os
import base64
from typing import List, Dict, Optional, Any
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
import io


class GoogleDriveReader:
    """A simple Google Drive reader using service account authentication."""
    
    def __init__(self, service_account_path: str = None, service_account_json: str = None):
        """
        Initialize the Google Drive reader.
        
        Args:
            service_account_path: Path to the service account JSON file (for local development)
            service_account_json: Service account JSON content as string (for production)
        """
        self.service_account_path = service_account_path
        self.service_account_json = service_account_json
        self.service = None
        self._authenticate()
    
    def _authenticate(self):
        """Authenticate using the service account credentials."""
        try:
            if self.service_account_json:
                # Use JSON string (for production/Heroku)
                import json
                service_account_info = json.loads(self.service_account_json)
                credentials = service_account.Credentials.from_service_account_info(
                    service_account_info,
                    scopes=['https://www.googleapis.com/auth/drive.readonly']
                )
            else:
                # Use file path (for local development)
                credentials = service_account.Credentials.from_service_account_file(
                    self.service_account_path,
                    scopes=['https://www.googleapis.com/auth/drive.readonly']
                )
            
            self.service = build('drive', 'v3', credentials=credentials)
        except Exception as e:
            raise Exception(f"Authentication failed: {str(e)}")
    
    def list_files(self, folder_id: Optional[str] = None, query: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        List files from Google Drive.
        
        Args:
            folder_id: Optional folder ID to list files from
            query: Optional search query
            
        Returns:
            List of file metadata dictionaries
        """
        if not self.service:
            raise Exception("Service not authenticated")
        
        try:
            # Build query
            q_parts = []
            if folder_id:
                q_parts.append(f"'{folder_id}' in parents")
            if query:
                q_parts.append(f"name contains '{query}'")
            
            q = " and ".join(q_parts) if q_parts else None
            
            results = self.service.files().list(
                q=q,
                pageSize=100,
                fields="nextPageToken, files(id, name, mimeType, size, modifiedTime, parents)"
            ).execute()
            
            return results.get('files', [])
        except Exception as e:
            raise Exception(f"Failed to list files: {str(e)}")
    
    def read_file(self, file_id: str) -> str:
        """
        Read the content of a file from Google Drive.
        
        Args:
            file_id: The ID of the file to read
            
        Returns:
            File content as string
        """
        if not self.service:
            raise Exception("Service not authenticated")
        
        try:
            # Get file metadata first
            file_metadata = self.service.files().get(fileId=file_id).execute()
            
            # Check if it's a Google Doc/Sheet/Slide
            mime_type = file_metadata.get('mimeType', '')
            
            if 'google-apps' in mime_type:
                # For Google Docs, Sheets, Slides - export as text
                if 'document' in mime_type:
                    request = self.service.files().export_media(fileId=file_id, mimeType='text/plain')
                elif 'spreadsheet' in mime_type:
                    request = self.service.files().export_media(fileId=file_id, mimeType='text/csv')
                elif 'presentation' in mime_type:
                    request = self.service.files().export_media(fileId=file_id, mimeType='text/plain')
                else:
                    raise Exception(f"Unsupported Google Apps file type: {mime_type}")
            else:
                # For regular files, download directly
                request = self.service.files().get_media(fileId=file_id)
            
            # Download the file
            fh = io.BytesIO()
            downloader = MediaIoBaseDownload(fh, request)
            done = False
            
            while not done:
                status, done = downloader.next_chunk()
            
            content = fh.getvalue().decode('utf-8')
            return content
            
        except Exception as e:
            raise Exception(f"Failed to read file {file_id}: {str(e)}")
    
    def search_files(self, query: str, file_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Search for files in Google Drive.
        
        Args:
            query: Search query
            file_type: Optional file type filter (e.g., 'pdf', 'doc', 'txt')
            
        Returns:
            List of matching files
        """
        if not self.service:
            raise Exception("Service not authenticated")
        
        try:
            # Build search query
            q_parts = [f"name contains '{query}'"]
            
            if file_type:
                if file_type == 'pdf':
                    q_parts.append("mimeType='application/pdf'")
                elif file_type == 'doc':
                    q_parts.append("(mimeType='application/vnd.google-apps.document' or mimeType='application/msword')")
                elif file_type == 'txt':
                    q_parts.append("mimeType='text/plain'")
                elif file_type == 'sheet':
                    q_parts.append("mimeType='application/vnd.google-apps.spreadsheet'")
            
            q = " and ".join(q_parts)
            
            results = self.service.files().list(
                q=q,
                pageSize=50,
                fields="nextPageToken, files(id, name, mimeType, size, modifiedTime, parents)"
            ).execute()
            
            return results.get('files', [])
        except Exception as e:
            raise Exception(f"Search failed: {str(e)}")
    
    def get_file_info(self, file_id: str) -> Dict[str, Any]:
        """
        Get detailed information about a specific file.
        
        Args:
            file_id: The ID of the file
            
        Returns:
            File metadata dictionary
        """
        if not self.service:
            raise Exception("Service not authenticated")
        
        try:
            file_info = self.service.files().get(
                fileId=file_id,
                fields="id, name, mimeType, size, modifiedTime, createdTime, parents, webViewLink, webContentLink"
            ).execute()
            
            return file_info
        except Exception as e:
            raise Exception(f"Failed to get file info: {str(e)}")


def main():
    """Example usage of the GoogleDriveReader class."""
    # Example usage - you would replace this with your actual service account path
    service_account_path = "service-account.json"
    
    if not os.path.exists(service_account_path):
        print(f"Service account file not found: {service_account_path}")
        print("Please place your service account JSON file in the current directory.")
        return
    
    try:
        # Initialize the reader
        reader = GoogleDriveReader(service_account_path)
        
        # Example: List all files
        print("Listing all files...")
        files = reader.list_files()
        for file in files[:5]:  # Show first 5 files
            print(f"- {file['name']} ({file['id']})")
        
        # Example: Search for specific files
        print("\nSearching for PDF files...")
        pdf_files = reader.search_files("", file_type="pdf")
        for file in pdf_files[:3]:  # Show first 3 PDF files
            print(f"- {file['name']} ({file['id']})")
        
    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()
