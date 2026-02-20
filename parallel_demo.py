from concurrent.futures import ThreadPoolExecutor
import time

def process_text(text):
    time.sleep(1)
    return text.upper()

texts = ["hello", "world", "parallel", "processing"]

with ThreadPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(process_text, texts))

print(results)