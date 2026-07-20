import re

def validate_user(data):
    errors = {}
    
    # email
    email = str(data.get("email", "")).strip()
    if not re.match(r"^\S+@\S+\.\S+$", email):
        errors["email"] = "Enter a valid email address"
        
    # full name
    if not str(data.get("fullName", "")).strip():
        errors["fullName"] = "Full name is required"
        
    # mobile number
    mobile = str(data.get("mobile", "")).strip()
    if not re.match(r"^[0-9]{10}$", mobile):
        errors["mobile"] = "Mobile number must be exactly 10 digits"
        
    # alternate mobile — optional but if provided must be 10 digits
    altMobile = str(data.get("altMobile", "")).strip()
    if altMobile and not re.match(r"^[0-9]{10}$", altMobile):
        errors["altMobile"] = "Alternate mobile must be exactly 10 digits"
        
    # college
    if not str(data.get("college", "")).strip():
        errors["college"] = "College name is required"
        
    # course
    if not str(data.get("course", "")).strip():
        errors["course"] = "Course is required"
        
    # interested country
    if not str(data.get("interestedCountry", "")).strip():
        errors["interestedCountry"] = "Please enter a country you are interested in"
        
    return errors