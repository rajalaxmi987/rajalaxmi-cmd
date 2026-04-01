import random
import string

def generate_password(length):
    """Generates a strong, random password of a specified length."""
    # Combine all possible characters: letters, digits, and symbols
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Ensure at least one of each character type is included for complexity
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    
    # If the desired length is greater than 4, fill the rest with random choices
    if length >= 4:
        for _ in range(length - 4):
            password.append(random.choice(characters))
    else:
        # For very short passwords (length < 4), use a simple combination
        password = random.choices(characters, k=length)

    # Shuffle the list of characters randomly to ensure randomness
    random.shuffle(password)
    
    # Join the characters to form the final password string
    return "".join(password)

def main():
    """Main function to handle user interaction."""
    print("Welcome to the Password Generator!")
    while True:
        try:
            length_input = input("Enter the desired password length (minimum 4 characters): ")
            password_length = int(length_input)
            
            if password_length < 4:
                print("Error: Password length must be at least 4 characters.")
                continue

            password = generate_password(password_length)
            print(f"Generated Password: {password}")
            
            # Ask if the user wants another password
            another = input("Generate another password? (yes/no): ").lower()
            if another != 'yes':
                print("Goodbye!")
                break
                
        except ValueError:
            print("Error: Invalid input. Please enter a valid number for the length.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
