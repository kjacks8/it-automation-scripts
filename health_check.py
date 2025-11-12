# -----------------------------------------------------------------------------
# STEP 6: Implement Logging/Reporting
# This script performs basic monitoring checks and logs the output to a file.
# -----------------------------------------------------------------------------

import socket
import psutil # A powerful cross-platform library for system monitoring
import datetime
import os

# --- Configuration ---
# The target to check for external network access (e.g., a Google DNS server)
EXTERNAL_HOST = "8.8.8.8" 
EXTERNAL_PORT = 53
TIMEOUT = 3
# The file path where all health check results will be appended
LOG_FILE = "health_check_log.txt" 

# --- Logging Function ---

def log_message(message):
    """Appends the formatted message to the defined log file."""
    # Write to log file (the main goal of this step)
    try:
        # 'a' stands for append mode, ensuring previous logs are kept
        with open(LOG_FILE, 'a') as f: 
            f.write(message + '\n')
    except Exception as e:
        # Fallback to console print if file writing fails
        print(f"ERROR: Could not write to log file: {e}")
        print(message)

# --- Check Functions (No changes here) ---

def check_network_connectivity():
    """Attempts a socket connection to an external host to confirm network access."""
    try:
        # Create a socket object
        socket.setdefaulttimeout(TIMEOUT)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Attempt to connect to the external host and port
        s.connect((EXTERNAL_HOST, EXTERNAL_PORT))
        s.close()
        
        return "SUCCESS", f"External connectivity confirmed to {EXTERNAL_HOST}:{EXTERNAL_PORT}"
    except Exception as e:
        return "FAILURE", f"External connectivity failed. Error: {e}"

def check_disk_usage(path='/'):
    """Checks the disk usage statistics for a given path (e.g., C: or /)."""
    try:
        # psutil.disk_usage returns a tuple: (total, used, free, percent)
        disk_info = psutil.disk_usage(path)
        
        # Convert bytes to Gigabytes (GB) for readability
        total_gb = round(disk_info.total / (1024**3), 2)
        used_gb = round(disk_info.used / (1024**3), 2)
        
        message = f"Disk: Total {total_gb} GB, Used {used_gb} GB, Percent Used: {disk_info.percent}%"
        
        # Check if usage is above a warning threshold (e.g., 85%)
        status = "WARNING" if disk_info.percent > 85 else "SUCCESS"
        
        return status, message
    except Exception as e:
        return "FAILURE", f"Disk check failed for path {path}. Error: {e}"

# --- Main Execution ---

def run_health_check():
    """Main function to run all checks, print results, and log them."""
    
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    # 1. Collect all output lines
    log_output = [
        "-" * 40,
        f"Health Check Run at: {timestamp}",
        "-" * 40,
    ]
    
    # 2. Run checks and append messages
    net_status, net_message = check_network_connectivity()
    log_output.append(f"[NETWORK] Status: {net_status}, Message: {net_message}")
    
    disk_path = 'C:\\' if os.name == 'nt' else '/'
    disk_status, disk_message = check_disk_usage(disk_path)
    log_output.append(f"[DISK] Status: {disk_status}, Message: {disk_message}")
    
    log_output.append("-" * 40)
    
    # Join all lines for a single, clean log entry
    full_log_entry = "\n".join(log_output)
    
    # Print to console for immediate confirmation
    print(full_log_entry) 
    
    # Log the full entry to the file
    log_message(full_log_entry)

if __name__ == "__main__":
    run_health_check()