# Discord Message Sender

A lightweight, Dockerized CLI tool to send messages to Discord using webhooks.

## Features

- Simple CLI interface
- Send text messages to Discord channels via webhooks
- Configurable via environment variables or command-line arguments
- Fully containerized with Docker
- Minimal dependencies (only `requests`)
- Proper error handling and validation

## Prerequisites

### 1. Get a Discord Webhook URL

1. Open Discord and navigate to the channel where you want to send messages
2. Click the gear icon (⚙️) next to the channel name to open **Channel Settings**
3. Go to **Integrations** → **Webhooks**
4. Click **New Webhook** (or **Create Webhook**)
5. Customize the webhook name and avatar if desired
6. Click **Copy Webhook URL**
7. Save this URL - you'll need it to send messages

The webhook URL will look like:
```
https://discord.com/api/webhooks/123456789012345678/abcdefghijklmnopqrstuvwxyz1234567890
```

## Installation & Usage

### Option 1: Docker (Recommended)

#### Build the Docker image:
```bash
docker build --platform linux/amd64 -t discord-sender .
```

#### Run with environment variable:
```bash
docker run --rm \
  -e DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_TOKEN" \
  discord-sender \
  --message "Hello from Docker!"
```

#### Run with webhook URL as argument:
```bash
docker run --rm discord-sender \
  --webhook "https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_TOKEN" \
  --message "Hello from Docker!"
```

### Option 2: Docker Compose

#### Setup:
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your webhook URL
nano .env  # or use your preferred editor
```

#### Build:
```bash
docker-compose build --build-arg BUILDPLATFORM=linux/amd64
```

#### Send a message:
```bash
docker-compose run --rm discord-sender --message "Hello from Docker Compose!"
```

### Option 3: Local Python

#### Install dependencies:
```bash
pip install -r requirements.txt
```

#### Run with environment variable:
```bash
export DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_TOKEN"
python discord_sender.py --message "Hello from Python!"
```

#### Run with webhook URL as argument:
```bash
python discord_sender.py \
  --webhook "https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_TOKEN" \
  --message "Hello from Python!"
```

## CLI Options

```
usage: discord_sender.py [-h] [-w WEBHOOK] -m MESSAGE

Send messages to Discord via webhook

options:
  -h, --help            show this help message and exit
  -w WEBHOOK, --webhook WEBHOOK
                        Discord webhook URL (overrides DISCORD_WEBHOOK_URL env var)
  -m MESSAGE, --message MESSAGE
                        Message to send to Discord

Environment Variables:
  DISCORD_WEBHOOK_URL    Discord webhook URL (can be overridden with --webhook)
```

## Configuration

The tool supports two configuration methods (CLI argument takes priority):

1. **Command-line argument**: `--webhook` or `-w`
2. **Environment variable**: `DISCORD_WEBHOOK_URL`

## Examples

### Send a simple message:
```bash
python discord_sender.py -m "Hello, Discord!"
```

### Send a multi-line message:
```bash
python discord_sender.py -m "Line 1
Line 2
Line 3"
```

### Use in a shell script:
```bash
#!/bin/bash
export DISCORD_WEBHOOK_URL="your-webhook-url"

# Send notification
python discord_sender.py -m "Backup completed successfully!"
```

### Use in automation (cron):
```bash
0 2 * * * cd /path/to/discord && docker-compose run --rm discord-sender -m "Daily backup completed"
```

## Error Handling

The tool includes comprehensive error handling:

- ✅ Validates webhook URL format
- ✅ Checks for empty messages
- ✅ Handles network timeouts
- ✅ Handles connection errors
- ✅ Provides clear error messages
- ✅ Returns appropriate exit codes (0 = success, 1 = failure)

## Security Notes

- **Never commit** your `.env` file or expose your webhook URL in public repositories
- Webhook URLs provide direct access to send messages to your Discord channel
- Use environment variables or secure secret management in production
- The `.env.example` file is safe to commit (it contains no real credentials)

## Troubleshooting

### "Invalid Discord webhook URL" error
- Ensure your webhook URL starts with `https://discord.com/api/webhooks/`
- Verify you copied the complete URL from Discord

### "Webhook not found (404)" error
- The webhook may have been deleted in Discord
- Create a new webhook and update your configuration

### "Request timed out" error
- Check your network connection
- Verify you can access discord.com
- Try increasing the timeout in the code if needed

### "Failed to connect to Discord" error
- Check your internet connection
- Verify Discord is not blocked by your firewall
- Ensure you're not behind a proxy that blocks Discord

## Development

### Project Structure:
```
.
├── discord_sender.py      # Main CLI application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker image configuration
├── docker-compose.yml    # Docker Compose setup
├── .env.example          # Environment variables template
└── README.md             # This file
```

### Run tests manually:
```bash
# Test with invalid webhook
python discord_sender.py --webhook "invalid-url" -m "test"

# Test with empty message
python discord_sender.py -m ""

# Test with valid webhook (should send message)
python discord_sender.py --webhook "YOUR_WEBHOOK_URL" -m "Test message"
```

## License

This project is provided as-is for use in your applications.

## Contributing

Feel free to submit issues or pull requests for improvements.
# Discord-Service
