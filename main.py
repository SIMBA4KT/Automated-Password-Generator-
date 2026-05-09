import argparse
import string
import secrets

def generate_password(length, use_symbols):
    # 1. Define the pool of characters
    characters = string.ascii_letters + string.digits
    if use_symbols:
        characters += string.punctuation

    # 2. Securely select random characters
    # We use 'secrets' instead of 'random' because it is cryptographically secure
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

def main():
    # 3. Setup the Argument Parser
    parser = argparse.ArgumentParser(description="Secure CLI Password Generator")
    
    # Add optional arguments
    parser.add_argument("-l", "--length", type=int, default=12, 
                        help="Length of the password (default: 12)")
    
    parser.add_argument("-s", "--symbols", action="store_true", 
                        help="Include symbols/punctuation")

    # 4. Parse the arguments from launch.json (or terminal)
    args = parser.parse_args()

    print("--- PASSWORD GENERATOR LOADING ---")
    
    # 5. Execute logic
    new_password = generate_password(args.length, args.symbols)
    
    print(f"Generated Password: {new_password}")

if __name__ == "__main__":
    main()