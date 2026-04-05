import datetime
import time

def log_message(message):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")

def check_power_time():
    now = datetime.datetime.now()
    
    # Target times: 3:30 PM, 3:31 PM, 3:33 PM
    target_times = [
        datetime.time(15, 47),  # 3:30 PM
        datetime.time(15, 49),  # 3:31 PM
        datetime.time(15, 51)   # 3:33 PM
    ]
    
    for target in target_times:
        target_dt = datetime.datetime.combine(now.date(), target)
        diff_seconds = (now - target_dt).total_seconds()
        
        # Trigger window: 0 to 60 seconds after target time
        if 0 <= diff_seconds < 60:
            return True, target.strftime("%I:%M %p")
    
    return False, None


if __name__ == "__main__":
    print("Power Scheduler Started")
    print("Target times: 3:30 PM, 3:31 PM, 3:33 PM")
    print("Logging: open power OR close power every minute")
    print("-" * 70)
    
    last_triggered = None
    last_log_minute = None
    
    while True:
        now = datetime.datetime.now()
        current_minute = now.strftime("%Y-%m-%d %H:%M")   # For logging once per minute
        now_str = now.strftime("%I:%M:%S %p")
        
        should_trigger, target_str = check_power_time()
        
        # Only log once per minute
        if current_minute != last_log_minute:
            if should_trigger and last_triggered != target_str:
                # Open Power
                log_message(f"open power (at {target_str})")
                last_triggered = target_str
            else:
                # Close Power (default state when not matching target)
                log_message(f"close power (current time: {now_str})")
                if last_triggered is not None:
                    last_triggered = None
            
            last_log_minute = current_minute
        
        # Check every 30 seconds
        time.sleep(30)