#!/usr/bin/env python3
"""
Discord Message Sender - CLI tool to send messages to Discord via webhooks
"""

import argparse
import os
import sys
import requests
from urllib.parse import urlparse


def validate_webhook_url(url):
    """Validate that the URL looks like a Discord webhook URL"""
    if not url:
        return False

    parsed = urlparse(url)
    return (
        parsed.scheme in ('http', 'https') and
        'discord.com' in parsed.netloc and
        '/api/webhooks/' in parsed.path
    )


def send_discord_message(webhook_url, message):
    """
    Send a message to Discord via webhook

    Args:
        webhook_url: Discord webhook URL
        message: Text message to send

    Returns:
        bool: True if successful, False otherwise
    """
    if not validate_webhook_url(webhook_url):
        print("Error: Invalid Discord webhook URL", file=sys.stderr)
        print("Expected format: https://discord.com/api/webhooks/...", file=sys.stderr)
        return False

    if not message or not message.strip():
        print("Error: Message cannot be empty", file=sys.stderr)
        return False

    payload = {
        "content": message
    }

    try:
        response = requests.post(
            webhook_url,
            json=payload,
            timeout=10
        )

        if response.status_code == 204:
            print("Message sent successfully!")
            return True
        elif response.status_code == 404:
            print("Error: Webhook not found (404). Please check your webhook URL.", file=sys.stderr)
            return False
        elif response.status_code == 400:
            print(f"Error: Bad request (400). {response.text}", file=sys.stderr)
            return False
        else:
            print(f"Error: Unexpected response ({response.status_code}): {response.text}", file=sys.stderr)
            return False

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please check your network connection.", file=sys.stderr)
        return False
    except requests.exceptions.ConnectionError:
        print("Error: Failed to connect to Discord. Please check your network connection.", file=sys.stderr)
        return False
    except requests.exceptions.RequestException as e:
        print(f"Error: Failed to send message: {e}", file=sys.stderr)
        return False


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Send messages to Discord via webhook",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --webhook "https://discord.com/api/webhooks/..." --message "Hello Discord"
  %(prog)s -m "Hello" # Using DISCORD_WEBHOOK_URL environment variable

Environment Variables:
  DISCORD_WEBHOOK_URL    Discord webhook URL (can be overridden with --webhook)
        """
    )

    parser.add_argument(
        '-w', '--webhook',
        help='Discord webhook URL (overrides DISCORD_WEBHOOK_URL env var)',
        default=None
    )

    parser.add_argument(
        '-m', '--message',
        required=True,
        help='Message to send to Discord'
    )

    args = parser.parse_args()

    # Get webhook URL from CLI arg or environment variable
    webhook_url = args.webhook or os.environ.get('DISCORD_WEBHOOK_URL')

    if not webhook_url:
        print("Error: Discord webhook URL not provided.", file=sys.stderr)
        print("Use --webhook argument or set DISCORD_WEBHOOK_URL environment variable.", file=sys.stderr)
        sys.exit(1)

    # Send the message
    success = send_discord_message(webhook_url, args.message)

    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
