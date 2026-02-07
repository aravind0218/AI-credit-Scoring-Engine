import re
import pandas as pd

def parse_sms_batch(sms_list):
    """
    Converts raw SMS strings into a structured DataFrame.
    """
    data = []
    # Regex: Looks for 'Rs. 5000' or 'INR 5000' and 'credited/debited'
    pattern = r"(?i)(rs\.?|inr)\s*([\d,]+).*?(credited|debited)"
    
    for sms in sms_list:
        match = re.search(pattern, sms)
        if match:
            # Clean amount (remove commas)
            amount = float(match.group(2).replace(',', ''))
            txn_type = match.group(3).lower()
            
            # Categorize
            category = "General"
            lower_sms = sms.lower()
            if "upi" in lower_sms: category = "UPI"
            if "salary" in lower_sms: category = "Salary"
            if "dream11" in lower_sms or "rummy" in lower_sms or "bet" in lower_sms: 
                category = "Gambling"
            
            data.append({
                "amount": amount,
                "type": txn_type, 
                "category": category
            })
            
    return pd.DataFrame(data)