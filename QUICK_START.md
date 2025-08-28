# 🚀 Quick Start: Create GPT with Google Drive Access

## ✅ What You Have Now

Your Google Drive reader is working perfectly! I can see your files:
- EscandalloR (folder)
- Menu celebracion 2025.xlsx
- DORADA AL LIMON (Google Sheet)
- SUSPIROS DE BACALAO.xlsx
- And more...

## 🎯 Next Steps to Create Your GPT

### Step 1: Start the API Server

```bash
# Option A: Use the startup script (recommended)
./start_gpt_server.sh

# Option B: Manual start
python3 gpt_api_server.py
```

The server will run at: `http://localhost:8080`

### Step 2: Make it Publicly Accessible

Install ngrok and expose your server:

```bash
# Download ngrok from: https://ngrok.com/download
# Then run:
ngrok http 8080
```

You'll get a URL like: `https://abc123.ngrok.io`

### Step 3: Create Your Custom GPT

1. Go to: https://chat.openai.com/gpts
2. Click "Create a GPT"
3. Configure it:

#### GPT Instructions:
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
Use the functions from `gpt_functions.json` in ChatGPT's function calling interface.

#### API Endpoints:
Replace `YOUR_NGROK_URL` with your actual ngrok URL:

- **List Files**: `https://YOUR_NGROK_URL/list_files`
- **Search Files**: `https://YOUR_NGROK_URL/search_files`
- **Read File**: `https://YOUR_NGROK_URL/read_file`
- **File Info**: `https://YOUR_NGROK_URL/file_info`

## 🧪 Test Your GPT

Once created, test with these prompts:

1. **"List all files in my Google Drive"**
2. **"Search for Excel files"**
3. **"Read the content of Menu celebracion 2025.xlsx"**
4. **"What recipe files do I have?"**

## 📁 Your Current Files

Based on the test, you have access to:
- Recipe files (DORADA AL LIMON, SUSPIROS DE BACALAO)
- Menu planning (Menu celebracion 2025.xlsx)
- Organized folders (EscandalloR)
- PDF recipes (Receta Pernil, Solomillo iberico, etc.)

## 🔧 Troubleshooting

- **Server won't start**: Check if port 8080 is free
- **ngrok not working**: Make sure you have a free account
- **GPT can't connect**: Verify the ngrok URL is correct
- **No files found**: Check that folders are shared with your service account

## 🎉 You're Ready!

Your GPT will be able to:
- Browse your recipe collection
- Read and analyze your menu plans
- Search through your documents
- Provide insights about your files

The setup is complete and working! Just follow the steps above to create your custom GPT.
