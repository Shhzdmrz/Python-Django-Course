# Write check_password(pw) that returns Weak, Medium or Strong
# Weak: shorter than 8 characters
# Strong: 8+ characters with a digit AND an uppercase letter
# Medium: anything else
# Bonus: require a special character like ! or @

def check_password(pw):
    if len(pw) < 8:
        return "Weak"
    elif len(pw) > 8:
        has_digit = False
        has_upper = False
        has_special = False
        special_characters = "!@#$%^&*"
        for ch in pw:
            if ch.isdigit():
                has_digit = True
            if ch.isupper():
                has_upper = True
            if ch in special_characters:
                has_special = True
        if has_digit and has_upper and has_special:
            return "Strong"
        else:
            return "Medium"
    else: 
        return "Medium"

print(check_password("abc"))
print(check_password("pakistan"))
print(check_password("Pakistan2026"))
print(check_password("abcdefgh")) #weak, medium
print(check_password("abcdef@h"))#medium
print(check_password("abcde2@h"))#medium, strong
print(check_password("abcdefgh2@"))#medium, strong

public static void add_two_numbers(int a, int b, int c = 10)
{

}

add_two_numbers(10,20);
add_two_numbers(10,20,30);


