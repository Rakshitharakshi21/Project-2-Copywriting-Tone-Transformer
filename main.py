# main.py
from prompt_builder import build_master_prompt
from ai_client import generate_copy

def main():
    print("=" * 50)
    print("DecodeLabs: Copywriting & Tone Transformer")
    print("=" * 50)
    
    # 1. Get User Variables
    product_name = input("Enter Product Name: ")
    
    # Simple validation to ensure they pick a platform we built rules for
    while True:
        platform = input("Enter Platform (LinkedIn / Instagram / Email): ")
        if platform.lower() in ["linkedin", "instagram", "email"]:
            break
        print("❌ Invalid platform. Please type exactly: LinkedIn, Instagram, or Email.")
        
    tone = input("Enter Tone (e.g., Professional, Witty, Urgent): ")
    
    # 2. Get Hyperparameters (Pressing Enter without typing anything will use the defaults)
    temp_input = input("Set Temperature (0.0 to 2.0) [Default: 0.7]: ")
    temperature = float(temp_input) if temp_input.strip() else 0.7
    
    top_p_input = input("Set Top_P (0.0 to 1.0) [Default: 0.9]: ")
    top_p = float(top_p_input) if top_p_input.strip() else 0.9
    
    print("\n⏳ Generating copy... Please wait.\n")
    
    # 3. Build the dynamic template using the file from Step 3
    final_prompt = build_master_prompt(product_name, platform, tone)
    
    # 4. Send to AI using the file from Step 4
    result = generate_copy(prompt=final_prompt, temperature=temperature, top_p=top_p)
    
    # 5. Output the result
    print("--- FINAL GENERATED COPY ---")
    print(result)
    print("----------------------------")
    
    # PRO-MOVE: Check if LLM actually followed length constraints
    if platform.lower() == "instagram" and len(result) > 150:
        print(f"⚠️ ENGINEER NOTE: Output is {len(result)} chars. The LLM probabilistically exceeded the 150 char limit constraint.")
    
    # --- EDGE FEATURE: COMPARISON MODE ---
    compare = input("\n🧪 Run Comparison Mode to see how Temperature changes the output? (y/n): ")
    
    if compare.lower() == 'y':
        print("\n" + "=" * 50)
        print("COMPARISON: Low Temp (0.2) vs High Temp (1.2)")
        print("=" * 50)
        
        print("\n[ ⚪ LOW TEMPERATURE (0.2) - Safe & Predictable ]")
        low_temp_result = generate_copy(prompt=final_prompt, temperature=0.2, top_p=top_p)
        print(low_temp_result)
        
        # Changed to 1.2 to prevent 8B model hallucination while still showing high variance
        print("\n[ 🔴 HIGH TEMPERATURE (1.2) - Highly Creative ]")
        high_temp_result = generate_copy(prompt=final_prompt, temperature=1.2, top_p=top_p)
        print(high_temp_result)
        print("=" * 50)

if __name__ == "__main__":
    main()