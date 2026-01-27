import time
from functools import wraps

# Simple in-memory tracker (In production, use Redis)
attempt_history = {}

def limit_attempts(max_tries=3, lockout_duration=60):
    def decorator(func):
        @wraps(func)
        def wrapper(username, *args, **kwargs):
            now = time.time()
            
            # Check if user is currently locked out
            if username in attempt_history:
                attempts, last_time = attempt_history[username]
                if attempts >= max_tries and (now - last_time) < lockout_duration:
                    remaining = int(lockout_duration - (now - last_time))
                    print(f"[!] Access Denied: {username} is locked out for {remaining}s")
                    return False
            
            # Execute the actual function
            result = func(username, *args, **kwargs)
            
            if not result: # If login failed
                attempts, _ = attempt_history.get(username, (0, 0))
                attempt_history[username] = (attempts + 1, now)
            else: # If login succeeded, reset history
                attempt_history.pop(username, None)
                
            return result
        return wrapper
    return decorator