import itertools
import time
import random

def crack_pin(secret_pin):
    chars = "0123456789"
    start_time = time.time()
    attempts = itertools.product(chars, repeat=5)
    total_attempts = 0
    
    print("🎯 A random PIN has been generated. Starting brute force attack...")

    for attempt in attempts:
        total_attempts += 1
        guess = "".join(attempt)
        
        print(f"Trying PIN: {guess}", end='\r')
        
        if guess == secret_pin:
            end_time = time.time()
            print(" " * 20, end='\r')
            print("\n🎉 PIN Cracked! 🎉")
            print(f"✅ The randomly generated PIN was: {guess}")
            print(f"Total attempts made: {total_attempts}")
            print(f"Time taken: {end_time - start_time:.4f} seconds")
            return
            
    print("\n❌ PIN not found. This should not happen in this simulation.")

if __name__ == "__main__":
    random_number = random.randint(0, 99999)
    target_pin = f"{random_number:05d}"
    crack_pin(target_pin)