import sys

try:
    # ⚠️ .so ဖိုင်အမည်က စာလုံးအသေး ဖြစ်လို့ yourgod လို့ပဲ အသေးနဲ့ ရေးရပါမယ်
    import yourgod
    
    if __name__ == "__main__":
        # ⚠️ function ခေါ်တဲ့အခါမှာလည်း yourgod.start() လို့ အသေးနဲ့ ခေါ်ပါ
        yourgod.start()

except ModuleNotFoundError:
    print("\033[1;31m[!] YourGod.so binary file မတွေ့ရပါ။\033[0m")
    sys.exit(1)
except Exception as e:
    print(f"\033[1;31m[!] External Error: {e}\033[0m")
    sys.exit(1)
