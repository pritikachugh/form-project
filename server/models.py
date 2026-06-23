import re
from datetime import datetime

def validate_user(data):
    errors = {}
    
    # name
    if not data.get("name") or not str(data.get("name")).strip():
        errors["name"] = "Name is required"
        
    # age
    age = data.get("age")
    if age is None:
        errors["age"] = "Age is required"
    elif not isinstance(age, (int, float)):
        errors["age"] = "Age must be a number"
    elif not (0 <= age <= 120):
        errors["age"] = "Age must be between 0 and 120"
        
    # mobile
    mobile = str(data.get("mobile", ""))
    if not re.match(r"^[0-9]{10}$", mobile):
        errors["mobile"] = "Mobile must be exactly 10 digits"
        
    # email
    email = str(data.get("email", ""))
    if not re.match(r"^\S+@\S+\.\S+$", email):
        errors["email"] = "Invalid email address"
        
    # address
    if not data.get("address") or not str(data.get("address")).strip():
        errors["address"] = "Address is required"
        
    return errors