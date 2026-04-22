# 📧 Email MCP Server for Claude Desktop

Send emails naturally through Claude Desktop using our hosted MCP server!

**🌐 Live Service:** `https://a2r-email-mcp-server.onrender.com`

---

## 🚀 Quick Start (5 Minutes Setup)

### Step 1: Get Your API Token
Contact us to get your free API token:
- **Email:** hello@yoursite.com
- **Discord:** [Your Discord]
- **Or open an issue on this GitHub repo**

### Step 2: Setup Claude Desktop

**Find your Claude Desktop config file:**
- **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`

**Add this configuration (replace `YOUR_API_TOKEN` with your actual token):**

```json
{
  "mcpServers": {
    "email-sender": {
      "transport": {
        "type": "sse",
        "url": "https://a2r-email-mcp-server.onrender.com/sse?api_token=YOUR_API_TOKEN"
      }
    }
  }
}
```

**Example with a real token:**
```json
{
  "mcpServers": {
    "email-sender": {
      "transport": {
        "type": "sse",
        "url": "https://a2r-email-mcp-server.onrender.com/sse?api_token=emcp_Mn80SLsiQfX9TVvRPT6oOMPVr_4Qaw6A"
      }
    }
  }
}
```

### Step 3: Get Mailjet Credentials

1. **Sign up at [Mailjet.com](https://mailjet.com)** (free account - 6,000 emails/month)
2. **Verify your email address** in Mailjet
3. **Go to Account Settings → API Keys**
4. **Copy your API Key and Secret Key** (you'll need these when Claude asks)

### Step 4: Restart Claude Desktop

**Important:** After saving the config file, completely restart Claude Desktop application.

### Step 5: Start Sending Emails!

Ask Claude naturally:

> "Send an email to john@company.com with subject 'Meeting Follow-up' saying 'Thanks for the great discussion today. Let's schedule a follow-up for next week.'"

**First time:** Claude will ask for your Mailjet credentials. Provide:
- Your Mailjet API Key
- Your Mailjet Secret Key  
- Your verified sender email address

**After that:** Just ask Claude to send emails naturally!

---

## 💬 Usage Examples

### Basic Email
> "Send email to user@domain.com saying 'Hello World'"

### Professional Email
> "Send a professional email to client@company.com with subject 'Project Update' including a summary of this week's progress"

### Follow-up Email
> "Send a follow-up email to the meeting attendees with the action items and next steps"

### Email with HTML
> "Send an email with both plain text and HTML formatting to announce our new product launch"

---

## 🔧 Troubleshooting

### Claude Desktop Not Connecting

**Symptoms:** Claude doesn't recognize email commands
**Solutions:**
1. Verify config file location is correct for your OS
2. Check JSON syntax is valid (use a JSON validator)
3. Ensure Claude Desktop is completely restarted
4. Wait 30 seconds after restart for connection to establish

### "Invalid API Token" Error

**Symptoms:** 401 Unauthorized errors
**Solutions:**
1. Double-check your API token spelling
2. Ensure no extra spaces in the token
3. Contact us if your token has expired
4. Try regenerating your token

### "Invalid Mailjet Credentials" Error

**Symptoms:** Email sending fails with credential error
**Solutions:**
1. Verify API Key and Secret Key from Mailjet dashboard
2. Ensure your sender email is verified in Mailjet
3. Check for typos in credentials
4. Try generating new API keys in Mailjet

### Email Not Delivered

**Symptoms:** Claude says email sent but recipient doesn't receive it
**Solutions:**
1. Check recipient's spam folder
2. Verify sender email is properly verified in Mailjet
3. Use the same email for sender and your Mailjet account
4. Check Mailjet dashboard for delivery status

### Service Unavailable

**Symptoms:** Cannot connect to MCP server
**Solutions:**
1. Server may be sleeping (free tier) - try again in 30 seconds
2. Check service status at: `https://a2r-email-mcp-server.onrender.com/`
3. Contact us if persistent issues

---

## 🛡️ Security & Privacy

- **Your email credentials stay private** - we never store your Mailjet API keys
- **API tokens control access** - only you can use your assigned token  
- **No email content storage** - emails go directly from our server to Mailjet
- **Open source** - review our code on GitHub

---

## 📊 Free Tier Limits

- **6,000 emails/month** via Mailjet free tier
- **200 emails/day** via Mailjet free tier
- **Service may sleep** after 15 minutes of inactivity (30 second wake-up)
- **Shared infrastructure** - fair usage policy applies

---

## 🚀 Advanced Configuration

### Multiple MCP Servers
You can add our email server alongside other MCP servers:

```json
{
  "mcpServers": {
    "email-sender": {
      "transport": {
        "type": "sse",
        "url": "https://a2r-email-mcp-server.onrender.com/sse?api_token=YOUR_TOKEN"
      }
    },
    "other-mcp-server": {
      "transport": {
        "type": "stdio",
        "command": "python",
        "args": ["/path/to/other/server.py"]
      }
    }
  }
}
```

### Custom Sender Names
You can customize your sender name when Claude asks for credentials:
- **From Email:** your-email@domain.com (must be verified in Mailjet)
- **From Name:** "Your Company" or "John Smith" (any name you want)

---

## 📱 Platform-Specific Setup

### macOS Setup
```bash
# Open config file in default editor
open "~/Library/Application Support/Claude/claude_desktop_config.json"

# Or create if it doesn't exist
mkdir -p "~/Library/Application Support/Claude"
echo '{}' > "~/Library/Application Support/Claude/claude_desktop_config.json"
```

### Windows Setup
```cmd
# Open config directory
explorer "%APPDATA%\Claude"

# Edit config file with notepad
notepad "%APPDATA%\Claude\claude_desktop_config.json"
```

### Linux Setup (if Claude Desktop supports it)
```bash
# Config would typically be at:
~/.config/claude/claude_desktop_config.json
```

---

## 🆘 Getting Help

### Need an API Token?
- **Email:** hello@yoursite.com with subject "Email MCP Token Request"
- **Include:** Your intended use case and expected email volume

### Technical Issues?
- **GitHub Issues:** [Open an issue](https://github.com/YOUR_USERNAME/email-mcp-server/issues)
- **Email Support:** support@yoursite.com

### Feature Requests?
- **GitHub Discussions:** Share your ideas
- **Community Discord:** [Join our Discord]

---

## 🎯 What's Next?

### Coming Soon
- **Bulk email support** for multiple recipients
- **Email templates** with variables
- **Delivery tracking** and analytics
- **Additional email providers** (SendGrid, AWS SES)

### Upgrade Options
- **Pro Plan ($5/month):** No service sleeping, faster performance
- **Team Plan ($25/month):** Multiple API tokens, priority support
- **Enterprise:** Custom deployment, SLA guarantees

---

## ❤️ Community

### Share Your Success
- **Twitter/X:** Tag us with your email automation wins
- **Reddit:** Share in r/ClaudeDesktop
- **Blog posts:** Write about your use cases

### Contribute
- **Star this repo** if it's helpful
- **Report bugs** via GitHub issues
- **Suggest improvements** via discussions
- **Share with friends** who use Claude Desktop

---

## 📄 License & Terms

- **Open Source:** MIT License
- **Service Terms:** Fair usage policy applies
- **Privacy:** We don't store your emails or Mailjet credentials
- **Availability:** Best effort uptime, no SLA on free tier

---

**🎉 Happy emailing with Claude Desktop!**

*Built with ❤️ for the Claude Desktop community*