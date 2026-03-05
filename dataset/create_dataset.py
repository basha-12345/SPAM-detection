"""
Create a built-in sample dataset for Email Spam Detection.
This script generates a spam.csv file with labeled email/SMS messages.
The dataset is based on common spam/ham patterns found in real-world data.
"""

import csv
import os

# Sample dataset with realistic spam and ham messages
MESSAGES = [
    # HAM messages (normal messages)
    ("ham", "Hey, how are you doing today?"),
    ("ham", "Can we meet for lunch tomorrow at noon?"),
    ("ham", "I'll be there in 10 minutes, wait for me."),
    ("ham", "Did you finish the assignment? I need some help with question 3."),
    ("ham", "Happy birthday! Hope you have a wonderful day!"),
    ("ham", "Please bring the documents to the office tomorrow."),
    ("ham", "Mom said dinner is ready. Come home soon."),
    ("ham", "Are you coming to the party tonight?"),
    ("ham", "I just got back from the gym. Feeling great!"),
    ("ham", "Let's study together for the exam this weekend."),
    ("ham", "The meeting has been rescheduled to 3 PM."),
    ("ham", "Can you pick up some groceries on your way home?"),
    ("ham", "Thanks for helping me yesterday, really appreciated it."),
    ("ham", "I sent you the report via email, please check."),
    ("ham", "Good morning! Have a nice day at work."),
    ("ham", "The weather is beautiful today, let's go for a walk."),
    ("ham", "I'll call you after the class ends."),
    ("ham", "Don't forget to submit the project before Friday."),
    ("ham", "Just finished reading that book you recommended. It was amazing!"),
    ("ham", "Can you send me the notes from today's lecture?"),
    ("ham", "We need to discuss the budget for next quarter."),
    ("ham", "I'm running late, traffic is terrible today."),
    ("ham", "How was your weekend? Did you go hiking?"),
    ("ham", "Please review the code changes I pushed yesterday."),
    ("ham", "The kids are doing well in school this semester."),
    ("ham", "Let me know when you're free, we need to talk."),
    ("ham", "I booked the tickets for the movie tonight."),
    ("ham", "Remember to take your medicine before sleeping."),
    ("ham", "The doctor's appointment is at 10 AM tomorrow."),
    ("ham", "I made some tea, come grab a cup."),
    ("ham", "What time does the train arrive?"),
    ("ham", "I forwarded you the email from the client."),
    ("ham", "Let's plan a trip for the summer holidays."),
    ("ham", "The AC technician will come between 2-4 PM."),
    ("ham", "Can you babysit the kids for a couple of hours?"),
    ("ham", "I left my keys at your place, can you keep them safe?"),
    ("ham", "Great presentation today! The team loved it."),
    ("ham", "I updated the spreadsheet with the latest numbers."),
    ("ham", "Your package has been delivered at the front door."),
    ("ham", "Do you want to grab coffee after work?"),
    ("ham", "The wifi password has been changed to hello123."),
    ("ham", "Sorry I missed your call, was in a meeting."),
    ("ham", "Please confirm your attendance for the seminar."),
    ("ham", "I just saw your message, replying now."),
    ("ham", "The car needs an oil change this week."),
    ("ham", "I hope you're feeling better now. Take rest."),
    ("ham", "Class has been cancelled for tomorrow."),
    ("ham", "Let's meet at the library at 5 PM."),
    ("ham", "I need your feedback on the design mockup."),
    ("ham", "We should catch up sometime this week."),
    ("ham", "I completed the first draft of the proposal."),
    ("ham", "Can you water the plants while I'm away?"),
    ("ham", "The interview went really well, I'm optimistic!"),
    ("ham", "Don't forget our anniversary dinner on Saturday."),
    ("ham", "I'll share the photos from the trip later today."),
    ("ham", "The landlord called about the rent payment."),
    ("ham", "Want to order pizza tonight?"),
    ("ham", "I submitted the application form this morning."),
    ("ham", "The printer in the office is not working again."),
    ("ham", "Let me know if you need a ride to the airport."),
    ("ham", "I cleaned the house today, it looks so much better."),
    ("ham", "The quarterly review is scheduled for next Monday."),
    ("ham", "Please pick up the dry cleaning before 6 PM."),
    ("ham", "I'm at the supermarket, do you need anything?"),
    ("ham", "The new restaurant downtown is really good, we should try it."),
    ("ham", "I passed the exam! So relieved and happy."),
    ("ham", "Can you help me move this Saturday?"),
    ("ham", "The power went out in our area, might take a while."),
    ("ham", "Good night, sleep well!"),
    ("ham", "I enrolled in a new online course on data science."),
    ("ham", "Please send me your updated resume."),
    ("ham", "I bought new curtains for the living room."),
    ("ham", "Your mom called, she wants you to call her back."),
    ("ham", "The gym membership expires next month, should we renew?"),
    ("ham", "I found a great deal on flight tickets to Goa."),
    ("ham", "Let's start the project early so we don't rush later."),
    ("ham", "Congrats on your promotion! Well deserved!"),
    ("ham", "I saved a seat for you in the front row."),
    ("ham", "The plumber fixed the leak, all good now."),

    # SPAM messages (unwanted/promotional/scam messages)
    ("spam", "Congratulations! You have won a $1000 Walmart gift card. Click here to claim now!"),
    ("spam", "WINNER!! You've been selected for a free cruise to the Bahamas! Call now!"),
    ("spam", "URGENT: Your bank account has been compromised. Click this link to verify immediately."),
    ("spam", "Free entry to win $5000 cash prize! Text WIN to 80808 now!"),
    ("spam", "You have been chosen to receive a free iPhone 15! Claim yours at www.freephones.com"),
    ("spam", "Act now! Limited time offer - 90% discount on luxury watches!"),
    ("spam", "Dear customer, your loan of $50,000 has been approved. Reply to accept."),
    ("spam", "Make money from home! Earn $3000/week with this simple trick!"),
    ("spam", "ALERT: Unusual activity detected on your credit card. Verify now: bit.ly/verify"),
    ("spam", "Congratulations, you've been pre-approved for a credit card with 0% interest!"),
    ("spam", "Hot singles in your area are waiting to meet you! Click here!"),
    ("spam", "You are a lucky winner of our monthly prize draw. Send your details to claim."),
    ("spam", "Buy one get one free on all medications! Order now at www.cheapmeds.com"),
    ("spam", "Your Netflix subscription is expiring! Click here to renew and get 3 months free!"),
    ("spam", "Earn extra income from home! No experience needed. Start today!"),
    ("spam", "FINAL WARNING: Your Amazon account will be suspended. Update payment info now!"),
    ("spam", "Get rich quick! Invest $100 and make $10,000 in just one week!"),
    ("spam", "Free trial of weight loss miracle pills! Lose 20 pounds in 2 weeks!"),
    ("spam", "Your mobile number has won 500,000 in an international lottery! Send details to claim."),
    ("spam", "Exclusive deal just for you! Get 80% off on designer brands today only!"),
    ("spam", "WARNING: Your computer has been infected with a virus. Download our antivirus now!"),
    ("spam", "Secret method revealed: Make $500/day working from your phone!"),
    ("spam", "Claim your free $200 grocery voucher! Limited time offer - act fast!"),
    ("spam", "Your PayPal account needs verification. Click here or your account will be locked."),
    ("spam", "Lose weight fast with our revolutionary diet plan! Results guaranteed in 7 days!"),
    ("spam", "You've won a brand new car! Call this number within 24 hours to claim your prize!"),
    ("spam", "Double your Bitcoin investment in 48 hours! Guaranteed returns!"),
    ("spam", "URGENT: IRS notice - you owe back taxes. Pay immediately to avoid legal action."),
    ("spam", "Free vacation package! All-inclusive trip to Hawaii. Click to book now!"),
    ("spam", "Congratulations! Your email has been selected for a cash prize of $25,000!"),
    ("spam", "Work from home and earn thousands! No skills required. Sign up now!"),
    ("spam", "LAST CHANCE: 95% off on premium software. Buy now before offer expires!"),
    ("spam", "Your phone bill is overdue. Pay now to avoid disconnection: fakepay.com/bill"),
    ("spam", "Miracle cure for all diseases! Order our herbal supplement today!"),
    ("spam", "You've been randomly selected to participate in our $100,000 giveaway!"),
    ("spam", "Cheap insurance quotes! Save up to 75% on car and home insurance today!"),
    ("spam", "BREAKING: New government grant program. Claim your $5,000 grant now!"),
    ("spam", "Meet beautiful people near you! Join our dating site for free today!"),
    ("spam", "Your student loan has been forgiven! Click here to confirm your information."),
    ("spam", "Amazing investment opportunity! Triple your money in just 30 days!"),
    ("spam", "Free gift card worth $500! Complete a short survey to claim yours now!"),
    ("spam", "ALERT: Suspicious login attempt on your Google account. Verify here immediately."),
    ("spam", "Buy cheap prescription drugs online! No prescription needed! Fast delivery!"),
    ("spam", "You qualified for a special government stimulus payment. Claim now!"),
    ("spam", "Exclusive crypto opportunity! Invest now and become a millionaire by next month!"),
    ("spam", "Your Apple ID has been locked. Click this link to unlock your account."),
    ("spam", "Free sample of our best-selling product! Just pay shipping and handling!"),
    ("spam", "CONGRATULATIONS! You are our 1,000,000th visitor! Click to claim your reward!"),
    ("spam", "Unlock your financial freedom! Learn how to make passive income today!"),
    ("spam", "URGENT: Your electricity will be cut off unless you pay immediately at this link."),
    ("spam", "Win a free trip around the world! Enter now at www.worldtrip-win.com"),
    ("spam", "Shocking secret the banks don't want you to know! Click here to find out!"),
    ("spam", "Free money! Government is giving away cash to qualified citizens. Apply now!"),
    ("spam", "Viagra and Cialis at 90% discount! Order online with free shipping!"),
    ("spam", "Your Facebook account has been hacked! Click here to secure it now!"),
    ("spam", "Make $10,000 per month with our affiliate marketing program! Join free!"),
    ("spam", "Limited spots available! Earn a degree online in just 6 months!"),
    ("spam", "FINAL NOTICE: Your warranty is about to expire. Call now to extend!"),
    ("spam", "Win an all-expenses-paid trip to Dubai! Register with your credit card now!"),
    ("spam", "You have unclaimed money waiting for you! Search our database to find it!"),
    ("spam", "Fast cash loans! Get approved in minutes with no credit check required!"),
]


def create_dataset():
    """Create the spam.csv dataset file."""
    output_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(output_dir, "spam.csv")

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["v1", "v2"])
        for label, message in MESSAGES:
            writer.writerow([label, message])

    print(f"Dataset created successfully at: {output_path}")
    print(f"Total messages: {len(MESSAGES)}")
    ham_count = sum(1 for label, _ in MESSAGES if label == "ham")
    spam_count = sum(1 for label, _ in MESSAGES if label == "spam")
    print(f"Ham messages: {ham_count}")
    print(f"Spam messages: {spam_count}")


if __name__ == "__main__":
    create_dataset()
