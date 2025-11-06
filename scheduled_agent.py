import schedule
import time
from datetime import datetime
from agent import CyberSecurityNewsAgent

def run_agent_job(style="thought-leader"):
    """Scheduled job to run the agent"""
    print(f"\n{'='*70}")
    print(f"⏰ Scheduled run started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*70}\n")
    
    agent = CyberSecurityNewsAgent()
    agent.run(hours=24, style=style)

def main():
    """
    Schedule the agent to run automatically
    Default: Every day at 9:00 AM
    """
    print("🕐 Cybersecurity News Agent - Scheduler Started")
    print("="*70)
    print("Schedule: Daily at 09:00 AM")
    print("Press Ctrl+C to stop")
    print("="*70)
    
    # Schedule the job
    schedule.every().day.at("09:00").do(run_agent_job)
    
    # Optional: Run immediately on start
    print("\n🚀 Running initial check now...\n")
    run_agent_job()
    
    # Keep running
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    except KeyboardInterrupt:
        print("\n\n⏹️  Scheduler stopped by user")

if __name__ == "__main__":
    main()
