#!/usr/bin/env python3



"""
███████╗██████╗ ███████╗███████╗    ██████╗  █████╗ ██╗     ███████╗███████╗████████╗██╗███╗   ██╗███████╗
██╔════╝██╔══██╗██╔════╝██╔════╝    ██╔══██╗██╔══██╗██║     ██╔════╝██╔════╝╚══██╔══╝██║████╗  ██║██╔════╝
█████╗  ██████╔╝█████╗  █████╗      ██████╔╝███████║██║     █████╗  ███████╗   ██║   ██║██╔██╗ ██║█████╗  
██╔══╝  ██╔══██╗██╔══╝  ██╔══╝      ██╔═══╝ ██╔══██║██║     ██╔══╝  ╚════██║   ██║   ██║██║╚██╗██║██╔══╝  
██║     ██║  ██║███████╗███████╗    ██║     ██║  ██║███████╗███████╗███████║   ██║   ██║██║ ╚████║███████╗
╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝    ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝

"""

"""
Bulk Email Sender Script
Author: Nejib Ben Yahia
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
import time
import sys
from typing import List, Dict
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bulk_email.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

class BulkEmailSender:
    def __init__(self, smtp_host: str, smtp_port: int, smtp_user: str, smtp_pass: str):
        """
        Initialize the bulk email sender with SMTP configuration
        
        Args:
            smtp_host (str): SMTP server hostname
            smtp_port (int): SMTP server port
            smtp_user (str): SMTP username/email
            smtp_pass (str): SMTP password
        """
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.smtp_user = smtp_user
        self.smtp_pass = smtp_pass
        self.smtp_connection = None
        
    def test_connection(self) -> bool:
        """Test SMTP connection and authentication"""
        try:
            # Create SSL context
            context = ssl.create_default_context()
            
            # Connect to SMTP server
            self.smtp_connection = smtplib.SMTP(self.smtp_host, self.smtp_port)
            self.smtp_connection.starttls(context=context)
            
            # Login
            self.smtp_connection.login(self.smtp_user, self.smtp_pass)
            logging.info("✅ SMTP connection successful!")
            return True
            
        except Exception as e:
            logging.error(f"❌ SMTP connection failed: {str(e)}")
            return False
    
    def read_emails_from_file(self, filename: str = "emails.txt") -> List[str]:
        """
        Read email addresses from a text file
        
        Args:
            filename (str): Path to the emails file
            
        Returns:
            List[str]: List of email addresses
        """
        emails = []
        try:
            if not os.path.exists(filename):
                logging.error(f"❌ File '{filename}' not found!")
                return emails
                
            with open(filename, 'r', encoding='utf-8') as file:
                for line_num, line in enumerate(file, 1):
                    line = line.strip()
                    if line and not line.startswith('#'):  # Skip empty lines and comments
                        # Basic email validation
                        if '@' in line and '.' in line:
                            emails.append(line)
                        else:
                            logging.warning(f"⚠️  Invalid email format at line {line_num}: {line}")
            
            logging.info(f"📧 Loaded {len(emails)} valid email addresses from {filename}")
            return emails
            
        except Exception as e:
            logging.error(f"❌ Error reading emails file: {str(e)}")
            return emails
    
    def read_html_letter(self, filename: str = "letter.html") -> str:
        """
        Read HTML letter template from file
        
        Args:
            filename (str): Path to the HTML letter file
            
        Returns:
            str: HTML content of the letter
        """
        try:
            if not os.path.exists(filename):
                logging.error(f"❌ File '{filename}' not found!")
                return ""
                
            with open(filename, 'r', encoding='utf-8') as file:
                content = file.read()
                
            # Add signature if not present
            if "Nejib Ben Yahia" not in content:
                content += '\n<br><br><hr><br>'
                content += '<p><strong>Best regards,</strong><br>'
                content += '<strong>Nejib Ben Yahia</strong></p>'
                
            logging.info(f"📝 Loaded HTML letter from {filename}")
            return content
            
        except Exception as e:
            logging.error(f"❌ Error reading HTML letter: {str(e)}")
            return ""
    
    def send_email(self, to_email: str, subject: str, html_content: str) -> bool:
        """
        Send a single email
        
        Args:
            to_email (str): Recipient email address
            subject (str): Email subject
            html_content (str): HTML content of the email
            
        Returns:
            bool: True if email sent successfully, False otherwise
        """
        try:
            # Create message
            msg = MIMEMultipart('alternative')
            msg['From'] = self.smtp_user
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Attach HTML content
            html_part = MIMEText(html_content, 'html')
            msg.attach(html_part)
            
            # Send email
            self.smtp_connection.send_message(msg)
            logging.info(f"✅ Email sent successfully to: {to_email}")
            return True
            
        except Exception as e:
            logging.error(f"❌ Failed to send email to {to_email}: {str(e)}")
            return False
    
    def send_bulk_emails(self, emails: List[str], subject: str, html_content: str, 
                         delay: float = 1.0) -> Dict[str, int]:
        """
        Send bulk emails with delay between sends
        
        Args:
            emails (List[str]): List of email addresses
            subject (str): Email subject
            html_content (str): HTML content of the email
            delay (float): Delay between emails in seconds
            
        Returns:
            Dict[str, int]: Statistics of sent/failed emails
        """
        if not self.smtp_connection:
            logging.error("❌ SMTP connection not established!")
            return {"sent": 0, "failed": 0, "total": len(emails)}
        
        stats = {"sent": 0, "failed": 0, "total": len(emails)}
        
        logging.info(f"🚀 Starting bulk email campaign to {len(emails)} recipients...")
        
        for i, email in enumerate(emails, 1):
            logging.info(f"📤 Sending email {i}/{len(emails)} to: {email}")
            
            if self.send_email(email, subject, html_content):
                stats["sent"] += 1
            else:
                stats["failed"] += 1
            
            # Add delay between emails (except for the last one)
            if i < len(emails) and delay > 0:
                logging.info(f"⏳ Waiting {delay} seconds before next email...")
                time.sleep(delay)
        
        logging.info(f"🎯 Bulk email campaign completed!")
        logging.info(f"📊 Results: {stats['sent']} sent, {stats['failed']} failed, {stats['total']} total")
        
        return stats
    
    def close_connection(self):
        """Close SMTP connection"""
        if self.smtp_connection:
            self.smtp_connection.quit()
            logging.info("🔌 SMTP connection closed")

def main():
    # Display FREE PALESTINE message and flag
    print("███████╗██████╗ ███████╗███████╗    ██████╗  █████╗ ██╗     ███████╗███████╗████████╗██╗███╗   ██╗███████╗")
    print("██╔════╝██╔══██╗██╔════╝██╔════╝    ██╔══██╗██╔══██╗██║     ██╔════╝██╔════╝╚══██╔══╝██║████╗  ██║██╔════╝")
    print("█████╗  ██████╔╝█████╗  █████╗      ██████╔╝███████║██║     █████╗  ███████╗   ██║   ██║██╔██╗ ██║█████╗  ")
    print("██╔══╝  ██╔══██╗██╔══╝  ██╔══╝      ██╔═══╝ ██╔══██║██║     ██╔══╝  ╚════██║   ██║   ██║██║╚██╗██║██╔══╝  ")
    print("██║     ██║  ██║███████╗███████╗    ██║     ██║  ██║███████╗███████╗███████║   ██║   ██║██║ ╚████║███████╗")
    print("╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝    ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═══╝╚══════╝")
    print()
    print("=" * 60)
    print("🚀 BULK EMAIL SENDER - By Nejib Ben Yahia")
    print("=" * 60)
    
    print("\n📧 Choose Email Sending Option:")
    print("1. Send to Specific Email")
    print("2. Send Bulk Emails")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    
    if choice not in ['1', '2']:
        print("❌ Invalid choice! Please enter 1 or 2.")
        return
    
    print("\n📧 Enter SMTP Configuration:")
    smtp_host = input("SMTP Host (e.g., smtp.gmail.com): ").strip()
    smtp_port = input("SMTP Port (e.g., 587): ").strip()
    smtp_user = input("SMTP Username/Email: ").strip()
    smtp_pass = input("SMTP Password: ").strip()
    
    if not all([smtp_host, smtp_port, smtp_user, smtp_pass]):
        print("❌ All fields are required!")
        return
    
    try:
        smtp_port = int(smtp_port)
    except ValueError:
        print("❌ Invalid port number!")
        return
    
    print("\n📝 Enter Email Details:")
    subject = input("Email Subject: ").strip()
    
    if not subject:
        print("❌ Subject is required!")
        return
    
    sender = BulkEmailSender(smtp_host, smtp_port, smtp_user, smtp_pass)
    
    print("\n🔗 Testing SMTP connection...")
    if not sender.test_connection():
        print("❌ Cannot proceed without valid SMTP connection!")
        return
    
    print("\n📁 Loading letter...")
    html_content = sender.read_html_letter("letter.html")
    
    if not html_content:
        print("❌ Could not load letter.html!")
        return
    
    if choice == '1':
        # Send to specific email
        specific_email = input("\n📧 Enter recipient email address: ").strip()
        if not specific_email or '@' not in specific_email or '.' not in specific_email:
            print("❌ Invalid email address!")
            return
        
        print(f"\n📋 Single Email Summary:")
        print(f"   Recipient: {specific_email}")
        print(f"   Subject: {subject}")
        print(f"   SMTP: {smtp_host}:{smtp_port}")
        
        confirm = input("\n❓ Proceed with sending email? (y/N): ").strip().lower()
        if confirm not in ['y', 'yes']:
            print("❌ Email cancelled!")
            return
        
        print("\n📤 Sending email...")
        if sender.send_email(specific_email, subject, html_content):
            print("✅ Email sent successfully!")
        else:
            print("❌ Failed to send email!")
    
    else:
        # Send bulk emails
        delay = input("\n⏱️ Delay between emails in seconds (default: 1.0): ").strip()
        
        try:
            delay = float(delay) if delay else 1.0
        except ValueError:
            delay = 1.0
        
        print("\n📁 Loading emails...")
        emails = sender.read_emails_from_file("emails.txt")
        
        if not emails:
            print("❌ No valid emails found in emails.txt!")
            return
        
        print(f"\n📋 Bulk Email Campaign Summary:")
        print(f"   Recipients: {len(emails)}")
        print(f"   Subject: {subject}")
        print(f"   Delay: {delay} seconds")
        print(f"   SMTP: {smtp_host}:{smtp_port}")
        
        confirm = input("\n❓ Proceed with sending bulk emails? (y/N): ").strip().lower()
        if confirm not in ['y', 'yes']:
            print("❌ Campaign cancelled!")
            return
        
        print("\n🚀 Starting bulk email campaign...")
        stats = sender.send_bulk_emails(emails, subject, html_content, delay)
        
        print("\n" + "=" * 60)
        print("📊 CAMPAIGN RESULTS")
        print("=" * 60)
        print(f"✅ Emails Sent: {stats['sent']}")
        print(f"❌ Emails Failed: {stats['failed']}")
        print(f"📧 Total Recipients: {stats['total']}")
        print(f"📈 Success Rate: {(stats['sent']/stats['total']*100):.1f}%")
    
    sender.close_connection()
    
    if choice == '1':
        print("\n🎉 Single email completed!")
    else:
        print("\n🎉 Campaign completed! Check bulk_email.log for detailed logs.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Campaign interrupted by user!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        logging.error(f"Unexpected error: {str(e)}")
