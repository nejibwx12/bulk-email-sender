# 🚀 Bulk Email Sender

A professional Python script for sending bulk emails using any SMTP server with custom configuration.

**Author:** Nejib Ben Yahia

## ✨ Features

- 🔐 **Custom SMTP Configuration** - Use any SMTP host, port, username, and password
- 📧 **Bulk Email Sending** - Send emails to multiple recipients efficiently
- 📝 **HTML Email Support** - Rich HTML email templates with styling
- ⏱️ **Configurable Delays** - Prevent spam filters with customizable delays
- 📊 **Detailed Logging** - Track email delivery status and results
- 🛡️ **SSL/TLS Security** - Secure email transmission
- 📁 **File-based Input** - Read emails from `emails.txt` and HTML from `letter.html`
- ✍️ **Auto-signature** - Automatically adds "Nejib Ben Yahia" signature

## 📋 Requirements

- **Python 3.6+** (uses only standard library modules)
- **SMTP Server** (Gmail, Outlook, custom server, etc.)
- **SMTP Credentials** (username/email and password)

## 🚀 Quick Start

### 1. **Prepare Your Files**

#### `emails.txt` - List of email addresses
```txt
# Add one email per line
john.doe@example.com
jane.smith@example.com
mike.johnson@example.com
# Lines starting with # are comments
```

#### `letter.html` - Your email template
```html
<!DOCTYPE html>
<html>
<body>
    <h1>Your Email Content</h1>
    <p>Your message here...</p>
    <!-- Signature will be auto-added -->
</body>
</html>
```

### 2. **Run the Script**
```bash
python bulk_email_sender.py
```

### 3. **Enter SMTP Details**
```
SMTP Host: smtp.gmail.com
SMTP Port: 587
SMTP Username: your.email@gmail.com
SMTP Password: your-app-password
```

### 4. **Configure Campaign**
```
Email Subject: Your Subject Here
Delay between emails: 2.0
```

## 🔧 SMTP Configuration Examples

### **Gmail**
- **Host:** `smtp.gmail.com`
- **Port:** `587` (TLS) or `465` (SSL)
- **Username:** Your Gmail address
- **Password:** App password (not regular password)

### **Outlook/Hotmail**
- **Host:** `smtp-mail.outlook.com`
- **Port:** `587`
- **Username:** Your Outlook email
- **Password:** Your password

### **Custom SMTP Server**
- **Host:** Your SMTP server address
- **Port:** Usually `25`, `587`, or `465`
- **Username:** Your SMTP username
- **Password:** Your SMTP password

## 📁 File Structure

```
bulk_email_sender/
├── bulk_email_sender.py    # Main script
├── emails.txt              # List of recipient emails
├── letter.html             # HTML email template
├── requirements.txt         # Dependencies (none external)
├── README.md               # This file
└── bulk_email.log          # Generated log file
```

## 🎯 Usage Examples

### **Basic Usage**
```bash
python bulk_email_sender.py
```

### **Custom Email File**
```python
sender = BulkEmailSender(host, port, user, pass)
emails = sender.read_emails_from_file("my_emails.txt")
```

### **Custom HTML Template**
```python
html_content = sender.read_html_letter("my_template.html")
```

## 📊 Output & Logging

### **Console Output**
```
🚀 BULK EMAIL SENDER - By Nejib Ben Yahia
============================================================

📧 Enter SMTP Configuration:
SMTP Host (e.g., smtp.gmail.com): smtp.gmail.com
SMTP Port (e.g., 587): 587
SMTP Username/Email: your.email@gmail.com
SMTP Password: ********

🔗 Testing SMTP connection...
✅ SMTP connection successful!

📁 Loading emails and letter...
📧 Loaded 10 valid email addresses from emails.txt
📝 Loaded HTML letter from letter.html

📋 Campaign Summary:
   Recipients: 10
   Subject: Professional Introduction
   Delay: 2.0 seconds
   SMTP: smtp.gmail.com:587

❓ Proceed with sending emails? (y/N): y

🚀 Starting bulk email campaign...
📤 Sending email 1/10 to: john.doe@example.com
✅ Email sent successfully to: john.doe@example.com
⏳ Waiting 2.0 seconds before next email...
...
```

### **Log File (`bulk_email.log`)**
```
2024-01-15 10:30:15,123 - INFO - ✅ SMTP connection successful!
2024-01-15 10:30:16,456 - INFO - 📧 Loaded 10 valid email addresses from emails.txt
2024-01-15 10:30:17,789 - INFO - 📝 Loaded HTML letter from letter.html
2024-01-15 10:30:18,012 - INFO - 🚀 Starting bulk email campaign to 10 recipients...
2024-01-15 10:30:18,234 - INFO - 📤 Sending email 1/10 to: john.doe@example.com
2024-01-15 10:30:19,567 - INFO - ✅ Email sent successfully to: john.doe@gmail.com
```

## ⚠️ Important Notes

### **Gmail Users**
- Enable 2-factor authentication
- Generate an "App Password" (not your regular password)
- Use the app password in the script

### **Rate Limiting**
- Most SMTP servers have sending limits
- Gmail: 500 emails/day for regular accounts
- Custom delays help avoid spam filters

### **Legal Compliance**
- Ensure you have permission to email recipients
- Include unsubscribe options for marketing emails
- Comply with CAN-SPAM and GDPR regulations

## 🔒 Security Features

- **SSL/TLS Encryption** for secure transmission
- **No password storage** - credentials not saved
- **Input validation** for email addresses
- **Error handling** for failed connections

## 🛠️ Customization

### **Modify Email Template**
Edit `letter.html` to change:
- Email content and styling
- Company branding
- Call-to-action buttons

### **Adjust Sending Delays**
- **Fast:** 0.5 seconds (use with caution)
- **Normal:** 1-2 seconds (recommended)
- **Slow:** 3-5 seconds (very safe)

### **Add Custom Fields**
Modify the script to include:
- Personalized greetings
- Dynamic content
- Attachment support

## 📞 Support

For questions or issues:
- **Author:** Nejib Ben Yahia
- **Script:** Bulk Email Sender v1.0
- **Python Version:** 3.6+

## 📄 License

This script is provided as-is for educational and professional use. Please ensure compliance with your email provider's terms of service and applicable laws.

---

**Happy Email Marketing! 🎉**
