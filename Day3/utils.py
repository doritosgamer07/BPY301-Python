"""Helpers for the branch sales reports."""

def to_usd(ringgit, rate=4.20):
    """Convert ringgit to US dollars, rounded to 2 decimals."""
    return round(ringgit / rate, 2)

def tidy_name(name):
    """Remove extra spaces and use capital letters."""
    return name.strip().title()

if __name__ == "__main__":
    print("TEST", to_usd(100))

def clean_amount(text):
    text = text.replace("RM", "").replace(",", "")
    return float(text.strip())

    

print(to_usd(100))