from .sms_parser import parse_sms_batch
from .cashflow_calc import calculate_monthly_metrics

def get_alternative_score(sms_list):
    if not sms_list: return 300
        
    # 1. Parse Text -> Dataframe
    df = parse_sms_batch(sms_list)
    
    # 2. Calculate Math Metrics
    metrics = calculate_monthly_metrics(df)
    
    # 3. Apply Scoring Logic
    score = 500 # Base
    
    # Income Points (Cap at 200 pts)
    score += min(metrics['total_inflow'] / 1000, 200)
    
    # Stability Points
    if metrics['salary_detected']:
        score += 100
        
    # Savings Points
    if metrics['savings_ratio'] > 0.2:
        score += 50
    elif metrics['savings_ratio'] < 0:
        score -= 50
        
    # Gambling Penalty
    gambling_txns = df[df['category'] == 'Gambling']
    if not gambling_txns.empty:
        score -= 150

    return int(min(max(score, 300), 900))