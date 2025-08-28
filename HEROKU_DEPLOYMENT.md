# 🚀 Deploy to Heroku with Secure Credentials

This guide shows you how to deploy your Google Drive GPT API to Heroku without exposing credentials in your GitHub repo.

## Prerequisites

- Heroku account: https://signup.heroku.com/
- Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli
- GitHub account with your repo

## Step 1: Convert Credentials to Base64

Run the conversion script to prepare your credentials:

```bash
python3 convert_credentials.py
```

This will output a base64 string and create a `.env.example` file.

## Step 2: Deploy to Heroku

### Option A: Deploy from GitHub (Recommended)

1. **Push your code to GitHub** (without credentials):
   ```bash
   git add .
   git commit -m "Add Heroku deployment files"
   git push origin main
   ```

2. **Connect GitHub to Heroku**:
   - Go to https://dashboard.heroku.com/
   - Create a new app
   - Go to "Deploy" tab
   - Connect to GitHub
   - Select your repository
   - Enable automatic deploys

3. **Set environment variables**:
   ```bash
   # Get the base64 string from convert_credentials.py output
   heroku config:set GOOGLE_SERVICE_ACCOUNT_BASE64='YOUR_BASE64_STRING_HERE'
   ```

4. **Deploy**:
   - Click "Deploy Branch" in Heroku dashboard
   - Or trigger a new commit to auto-deploy

### Option B: Deploy via Heroku CLI

1. **Login to Heroku**:
   ```bash
   heroku login
   ```

2. **Create app**:
   ```bash
   heroku create your-gpt-drive-app
   ```

3. **Set environment variables**:
   ```bash
   heroku config:set GOOGLE_SERVICE_ACCOUNT_BASE64='YOUR_BASE64_STRING_HERE'
   ```

4. **Deploy**:
   ```bash
   git push heroku main
   ```

## Step 3: Verify Deployment

1. **Check your app URL**:
   ```bash
   heroku open
   ```

2. **Test the health endpoint**:
   ```bash
   curl https://your-app-name.herokuapp.com/health
   ```

3. **Test API endpoints**:
   ```bash
   curl -X POST https://your-app-name.herokuapp.com/list_files \
     -H "Content-Type: application/json" \
     -d '{"limit": 3}'
   ```

## Step 4: Configure Your GPT

Update your GPT configuration with the Heroku URL:

- **List Files**: `https://your-app-name.herokuapp.com/list_files`
- **Search Files**: `https://your-app-name.herokuapp.com/search_files`
- **Read File**: `https://your-app-name.herokuapp.com/read_file`
- **File Info**: `https://your-app-name.herokuapp.com/file_info`

## Security Benefits

✅ **No credentials in GitHub**: Your service account JSON is never committed
✅ **Environment variables**: Credentials stored securely in Heroku
✅ **Base64 encoding**: Additional layer of obfuscation
✅ **Automatic HTTPS**: Heroku provides SSL certificates
✅ **No local server needed**: Always available for your GPT

## Troubleshooting

### Common Issues:

1. **"Authentication failed"**:
   - Check that the base64 string is correct
   - Verify the service account has proper permissions

2. **"Build failed"**:
   - Check that all files are committed to GitHub
   - Verify `Procfile` and `runtime.txt` are present

3. **"App not found"**:
   - Make sure you're using the correct app name
   - Check that the app is deployed successfully

### Debug Commands:

```bash
# Check app logs
heroku logs --tail

# Check config vars
heroku config

# Restart app
heroku restart

# Check app status
heroku ps
```

## Alternative: Direct JSON Environment Variable

If base64 doesn't work, you can also set the JSON directly:

```bash
# Get the JSON content
cat service-account.json | heroku config:set GOOGLE_SERVICE_ACCOUNT_JSON=-
```

## Cost

- **Free tier**: No longer available on Heroku
- **Basic dyno**: $7/month (recommended for GPT usage)
- **Eco dyno**: $5/month (sleeps after 30 minutes of inactivity)

## Next Steps

1. **Test your deployed API** with the endpoints above
2. **Update your GPT** with the new Heroku URLs
3. **Monitor usage** in Heroku dashboard
4. **Set up logging** if needed for debugging

Your GPT will now have reliable, secure access to your Google Drive files! 🎉
