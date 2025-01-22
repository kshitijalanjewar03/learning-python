# Type Hints
from typing import List, Dict, Union, Optional

def process_items(items: List[str]) -> Dict[str, int]:
    return {item: len(item) for item in items}

print(process_items(["python", "typing"]))
