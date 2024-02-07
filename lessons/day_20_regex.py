# Regular Expressions
import re
text = "The price is $120.00"
match = re.search(r'\$\d+\.\d+', text)
if match:
    print("Price found:", match.group())
