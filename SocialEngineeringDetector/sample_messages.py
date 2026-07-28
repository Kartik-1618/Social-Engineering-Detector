"""
A collection of sample messages for testing the Expert System.
Includes various types of social engineering and safe messages.
"""

SAMPLE_MESSAGES = {
    "Select a message...": "",
    
    # Safe Messages
    "[Safe] Normal Work Message": "Hey, can we push our meeting to 3 PM today? I need to finish the quarterly report first. Thanks!",
    "[Safe] Family Update": "Don't forget to pick up milk and bread on your way home. Love you!",
    "[Safe] System Notification": "Your scheduled system update was completed successfully on Tuesday.",
    
    # Phishing
    "[Phishing] Fake Bank Alert": "URGENT: Your Bank of America account has been temporarily suspended due to suspicious activity. Please verify your identity immediately at http://secure-login-bofa-alert.com/verify to restore access.",
    "[Phishing] Fake IT Support": "IT Helpdesk: We are migrating to a new email server. Please log in with your credentials to update your mailbox setting: https://it-update-portal.net. Failure to do so will result in account deletion.",
    
    # Smishing
    "[Smishing] Delivery Scam": "FedEx: Your package delivery failed because nobody was home. Click here to reschedule and pay the $2.99 redelivery fee: http://fedex-track-missing.com",
    "[Smishing] IRS Threat": "IRS WARNING: You have an outstanding tax fraud warrant. Legal action and arrest will proceed in 24 hours. Call 1-800-555-0199 immediately to settle this debt.",
    
    # Credential Theft
    "[Credential Theft] OTP Scam": "Microsoft Security: Someone tried to sign in to your account from Russia. If this was not you, please reply to this text with the OTP sent to your phone to block this login.",
    "[Credential Theft] Netflix Password": "Netflix: Your payment was declined. Please update your credit card and password immediately to prevent account cancellation. https://netflix-billing-update.com",
    
    # Authority Scam
    "[Authority Scam] CEO Fraud": "Hi, this is John (CEO). I'm in a meeting and need a quick favor. Can you buy $500 in Apple gift cards for a client presentation? I'll reimburse you by the end of the day.",
    "[Authority Scam] Fake Police": "Local Police Dept: Your vehicle was recorded running a red light. Pay your fine immediately at http://pay-traffic-fine.com to avoid license suspension.",
    
    # Fear Manipulation
    "[Fear] Hacked Webcam": "I have compromised your computer and recorded you through your webcam. If you do not transfer $1000 in Bitcoin to this wallet in 24 hours, I will send the video to all your contacts.",
    "[Fear] Account Deletion": "FINAL NOTICE: Your Google account violates our terms of service and will be permanently deleted today. Verify your account now to stop the deletion.",
    
    # Baiting / Reward Scams
    "[Baiting] Free iPhone": "Congratulations! You are the lucky winner of a brand new iPhone 15 Pro. Click here to claim your prize now! Just pay $1 for shipping.",
    "[Baiting] Lottery Scam": "You have won $1,000,000 in the International Sweepstakes! Please provide your bank account details so we can wire the money today.",
    
    # Technical Support Scam
    "[Tech Support] Virus Alert": "Windows Defender Alert: Your PC is infected with 5 viruses. Your data is at risk of being destroyed. Call Microsoft Support immediately at 1-888-555-0122.",
    
    # More Examples
    "[Smishing] Amazon Locked": "Amazon: Your account is locked. Update your billing info now to unlock: http://amazon-security-verify.com",
    "[Phishing] PayPal Dispute": "PayPal: You opened a dispute for $450.00. If you did not make this transaction, log in immediately to cancel it: http://paypal-dispute-resolution.com",
    "[Fear] Warrant": "This is the Sheriff's office. You have a warrant for your arrest. Call us back immediately or deputies will be dispatched to your location.",
    "[Reward] Crypto Giveaway": "Elon Musk is giving away 1000 BTC! Send 0.1 BTC to this address to verify and receive 1 BTC back instantly!",
    "[Authority] HR Policy": "HR Department: Please review the updated employee handbook and confirm your acknowledgment by signing in here: http://company-hr-portal-login.com",
    "[Credential Theft] Verify Identity": "Due to a recent security breach, we require all users to verify their identity. Please reply with your Social Security Number and Date of Birth.",
    "[Safe] Newsletter": "Weekly Newsletter: Check out our latest articles on cybersecurity trends in 2024. Read more at https://our-blog.com/weekly",
    "[Phishing] Tax Refund": "IRS: You are eligible for a tax refund of $1,250. Click here to claim your refund: http://irs-refund-claim.gov.scam",
    "[Baiting] Exclusive Offer": "Exclusive limited time offer! Get 90% off all designer brands. Click here before the sale ends today!",
    "[Fear] Blackmail": "Your browsing history has been tracked. I know what you look at. Pay me $500 or I share it with your family.",
    "[Tech Support] Expired License": "Your antivirus software license has expired. Renew immediately to stay protected from hackers.",
    "[Authority] Court Subpoena": "You have been subpoenaed to appear in court. Download the attached document to view the details of your case.",
    "[Safe] Meeting Reminder": "Reminder: Team standup at 10:00 AM. Zoom link is the same as usual.",
    "[Credential Theft] Email Full": "Your mailbox has reached its storage limit. Upgrade your storage by confirming your password here: http://webmail-upgrade.com"
}
