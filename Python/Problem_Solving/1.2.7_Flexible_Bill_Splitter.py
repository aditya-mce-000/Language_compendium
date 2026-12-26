def split_bill(total, people = 2, tip_percent = 10):
    return ((1 + (tip_percent/100))*total)/people

print(f"Share_per_person: {split_bill(1000, 5, 20)}")
# Positional
# Keyword
# Mixed : Positional First