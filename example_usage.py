#!/usr/bin/env python3
"""
Example usage of the Google Drive Reader for ChatGPT integration.
This script demonstrates various ways to interact with Google Drive files.
"""

from google_drive_reader import GoogleDriveReader
import json
import os


def example_basic_operations():
    """Demonstrate basic file operations."""
    print("=== Basic Operations Example ===")
    
    # Initialize the reader
    reader = GoogleDriveReader("service-account.json")
    
    # List all files (first 10)
    print("Listing first 10 files:")
    files = reader.list_files()
    for i, file in enumerate(files[:10]):
        print(f"{i+1}. {file['name']} (ID: {file['id']})")
    
    print(f"\nTotal files found: {len(files)}")


def example_search_operations():
    """Demonstrate search operations."""
    print("\n=== Search Operations Example ===")
    
    reader = GoogleDriveReader("service-account.json")
    
    # Search for PDF files
    print("Searching for PDF files:")
    pdf_files = reader.search_files("", file_type="pdf")
    for file in pdf_files[:5]:
        print(f"- {file['name']} (ID: {file['id']})")
    
    # Search for files containing "report"
    print("\nSearching for files containing 'report':")
    report_files = reader.search_files("report")
    for file in report_files[:5]:
        print(f"- {file['name']} (ID: {file['id']})")


def example_file_reading():
    """Demonstrate reading file content."""
    print("\n=== File Reading Example ===")
    
    reader = GoogleDriveReader("service-account.json")
    
    # Get a sample text file to read
    text_files = reader.search_files("", file_type="txt")
    
    if text_files:
        sample_file = text_files[0]
        print(f"Reading file: {sample_file['name']}")
        
        try:
            content = reader.read_file(sample_file['id'])
            print(f"Content preview (first 200 chars):")
            print(content[:200] + "..." if len(content) > 200 else content)
        except Exception as e:
            print(f"Error reading file: {e}")
    else:
        print("No text files found to read")


def example_file_metadata():
    """Demonstrate getting file metadata."""
    print("\n=== File Metadata Example ===")
    
    reader = GoogleDriveReader("service-account.json")
    
    # Get metadata for first file
    files = reader.list_files()
    if files:
        sample_file = files[0]
        print(f"Getting metadata for: {sample_file['name']}")
        
        try:
            metadata = reader.get_file_info(sample_file['id'])
            print("File Metadata:")
            print(f"- Name: {metadata.get('name')}")
            print(f"- Type: {metadata.get('mimeType')}")
            print(f"- Size: {metadata.get('size', 'Unknown')} bytes")
            print(f"- Created: {metadata.get('createdTime')}")
            print(f"- Modified: {metadata.get('modifiedTime')}")
            print(f"- Web Link: {metadata.get('webViewLink')}")
        except Exception as e:
            print(f"Error getting metadata: {e}")


def example_folder_operations():
    """Demonstrate folder-specific operations."""
    print("\n=== Folder Operations Example ===")
    
    reader = GoogleDriveReader("service-account.json")
    
    # Note: You would need to replace this with an actual folder ID
    # You can get folder IDs from the URL when viewing a folder in Google Drive
    folder_id = "YOUR_FOLDER_ID_HERE"  # Replace with actual folder ID
    
    if folder_id != "YOUR_FOLDER_ID_HERE":
        print(f"Listing files in folder {folder_id}:")
        folder_files = reader.list_files(folder_id=folder_id)
        for file in folder_files[:5]:
            print(f"- {file['name']} (ID: {file['id']})")
    else:
        print("To test folder operations, replace 'YOUR_FOLDER_ID_HERE' with an actual folder ID")


def example_chatgpt_integration():
    """Example of how ChatGPT might use this script."""
    print("\n=== ChatGPT Integration Example ===")
    
    reader = GoogleDriveReader("service-account.json")
    
    # Simulate ChatGPT asking for specific information
    print("ChatGPT: 'Show me all PDF files in your Google Drive'")
    
    pdf_files = reader.search_files("", file_type="pdf")
    print("Response:")
    if pdf_files:
        for file in pdf_files:
            print(f"- {file['name']} (ID: {file['id']})")
    else:
        print("No PDF files found.")
    
    print("\nChatGPT: 'Read the content of the first text file you find'")
    
    text_files = reader.search_files("", file_type="txt")
    if text_files:
        try:
            content = reader.read_file(text_files[0]['id'])
            print(f"Response: Here's the content of '{text_files[0]['name']}':")
            print(content[:300] + "..." if len(content) > 300 else content)
        except Exception as e:
            print(f"Error reading file: {e}")
    else:
        print("Response: No text files found.")


def main():
    """Run all examples."""
    if not os.path.exists("service-account.json"):
        print("Error: service-account.json not found!")
        print("Please place your Google service account JSON file in the current directory.")
        return
    
    try:
        example_basic_operations()
        example_search_operations()
        example_file_reading()
        example_file_metadata()
        example_folder_operations()
        example_chatgpt_integration()
        
    except Exception as e:
        print(f"Error running examples: {e}")
        print("Make sure your service account has access to Google Drive files.")


if __name__ == "__main__":
    main()
