"""MCP tools definitions for email operations"""


def get_mcp_tools():
    """Return list of available MCP tools"""
    return [
        {
            "name": "send_email",
            "description": "Send a single email using Gmail SMTP",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "to_email": {
                        "type": "string",
                        "format": "email",
                        "description": "Recipient email address"
                    },
                    "to_name": {
                        "type": "string",
                        "description": "Recipient name"
                    },
                    "subject": {
                        "type": "string",
                        "description": "Email subject"
                    },
                    "text_content": {
                        "type": "string",
                        "description": "Plain text email content"
                    },
                    "html_content": {
                        "type": "string",
                        "description": "HTML email content (optional)"
                    }
                },
                "required": ["to_email", "subject", "text_content"]
            }
        }
    ]


async def handle_tool_call(tool_name: str, arguments: dict):
    """Handle tool execution"""
    from email_sender import EmailSender

    if tool_name == "send_email":
        sender = EmailSender()
        result = await sender.send_single_email(arguments)
        return {
            "content": [
                {
                    "type": "text",
                    "text": f"✅ Email sent successfully to {arguments['to_email']}"
                }
            ]
        }

    raise Exception(f"Unknown tool: {tool_name}")