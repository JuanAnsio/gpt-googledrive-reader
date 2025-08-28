# How to Create a GPT with Google Drive Access

This guide will help you create a custom GPT in ChatGPT that can read and analyze files from your Google Drive.

## Prerequisites

✅ You already have:
- Google service account set up
- Python script working
- Dependencies installed

## Option 1: Function Calling (Recommended)

### Step 1: Start the API Server

1. Install Flask:
   ```bash
   pip3 install flask==3.0.0
   ```

2. Start the API server:
   ```bash
   python3 gpt_api_server.py
   ```

3. The server will start at `http://localhost:5000`

### Step 2: Make the Server Publicly Accessible

You need to make your local server accessible to ChatGPT. You have several options:

#### Option A: Use ngrok (Easiest)
1. Install ngrok: https://ngrok.com/download
2. In a new terminal, run:
   ```bash
   ngrok http 5000
   ```
3. Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`)

#### Option B: Deploy to a Cloud Service
- **Railway**: https://railway.app/
- **Render**: https://render.com/
- **Heroku**: https://heroku.com/
- **Vercel**: https://vercel.com/

### Step 3: Create Your Custom GPT

1. Go to https://chat.openai.com/gpts
2. Click "Create a GPT"
3. Configure your GPT:

#### Instructions for the GPT:
```
You are a helpful assistant that can access and analyze files from Google Drive. You can:

1. List files from Google Drive
2. Search for specific files by name or type
3. Read the content of files
4. Get detailed information about files

When users ask about their files, use the available functions to access their Google Drive and provide helpful analysis.

Always be helpful and provide context about the files you're accessing.
```

#### Function Definitions:
Use the functions from `gpt_functions.json` in the ChatGPT function calling interface.

#### API Endpoints:
Replace `YOUR_NGROK_URL` with your actual ngrok URL:

- **List Files**: `https://YOUR_NGROK_URL/list_files`
- **Search Files**: `https://YOUR_NGROK_URL/search_files`
- **Read File**: `https://YOUR_NGROK_URL/read_file`
- **File Info**: `https://YOUR_NGROK_URL/file_info`

## Option 2: Direct Integration (Simpler but Limited)

### Step 1: Upload Your Script to ChatGPT

1. In your GPT creation, go to "Knowledge" section
2. Upload the `google_drive_reader.py` file
3. Add instructions for the GPT to use the script

### Step 2: GPT Instructions
```
You have access to a Google Drive reader script. When users ask about their files, you can:

1. Use the GoogleDriveReader class to access their files
2. List files using reader.list_files()
3. Search files using reader.search_files()
4. Read file content using reader.read_file()

The script requires a service account JSON file to be present as 'service-account.json'.

Always ask users to provide the file ID if they want to read specific files.
```

## Option 3: Advanced - Custom Actions

### Step 1: Create OpenAPI Specification

Create a file called `openapi.yaml`:

```yaml
openapi: 3.0.0
info:
  title: Google Drive API
  description: API for accessing Google Drive files
  version: 1.0.0
servers:
  - url: https://YOUR_NGROK_URL
paths:
  /list_files:
    post:
      summary: List files from Google Drive
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              properties:
                folder_id:
                  type: string
                query:
                  type: string
                limit:
                  type: integer
                  default: 50
      responses:
        '200':
          description: List of files
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  files:
                    type: array
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                        name:
                          type: string
                        type:
                          type: string
                        size:
                          type: string
                        modified:
                          type: string
  /search_files:
    post:
      summary: Search for files in Google Drive
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - query
              properties:
                query:
                  type: string
                file_type:
                  type: string
                  enum: [pdf, doc, txt, sheet, image]
                limit:
                  type: integer
                  default: 20
      responses:
        '200':
          description: Search results
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  files:
                    type: array
                    items:
                      type: object
                      properties:
                        id:
                          type: string
                        name:
                          type: string
                        type:
                          type: string
                        size:
                          type: string
                        modified:
                          type: string
  /read_file:
    post:
      summary: Read content of a file
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - file_id
              properties:
                file_id:
                  type: string
                max_length:
                  type: integer
                  default: 10000
      responses:
        '200':
          description: File content
          content:
            application/json:
              schema:
                type: object
                properties:
                  success:
                    type: boolean
                  file_info:
                    type: object
                    properties:
                      id:
                        type: string
                      name:
                        type: string
                      type:
                        type: string
                      size:
                        type: string
                      modified:
                        type: string
                  content:
                    type: string
                  content_length:
                    type: integer
```

### Step 2: Configure GPT Actions

1. In your GPT creation, go to "Actions"
2. Import the OpenAPI specification
3. Configure the authentication (if needed)

## Testing Your GPT

Once your GPT is created, test it with these prompts:

1. **"List all files in my Google Drive"**
2. **"Search for PDF files"**
3. **"Read the content of [specific file name]"**
4. **"What files do I have about recipes?"**

## Security Considerations

1. **Keep your service account secure**: Never share your `service-account.json` file
2. **Use HTTPS**: Always use HTTPS URLs for your API endpoints
3. **Limit access**: Only share the specific folders you want the GPT to access
4. **Monitor usage**: Check your Google Cloud Console for API usage

## Troubleshooting

### Common Issues:

1. **"Connection refused"**: Make sure your API server is running
2. **"Authentication failed"**: Check your service account JSON file
3. **"No files found"**: Ensure you've shared folders with the service account
4. **"Function not found"**: Check that your function definitions match the API endpoints

### Debug Steps:

1. Test your API server locally first
2. Check the server logs for errors
3. Verify your ngrok tunnel is working
4. Test the API endpoints with curl or Postman

## Example Usage

Once set up, your GPT can:

- **"Show me all my recipe files"** → Lists recipe-related files
- **"Read the content of my latest report"** → Reads and analyzes the file
- **"Find all PDF files from last month"** → Searches and filters files
- **"Summarize the content of [file name]"** → Reads and provides analysis

This setup gives your GPT powerful access to your Google Drive files while maintaining security and control over what it can access.
