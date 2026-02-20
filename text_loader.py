from concurrent.futures import ThreadPoolExecutor
import time

# Load text file
def load_text(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

# Break text into chunks (sentence-based splitting)
def chunk_text(text):
    sentences = text.split(".")
    return [sentence.strip() for sentence in sentences if sentence.strip()]

# Process each chunk (Simulated work)
def process_chunk(chunk):
    time.sleep(1)  # Simulate processing delay
    return chunk.upper()

#  Main execution
if __name__ == "__main__":
    file_path = "sample.txt"

    text = load_text(file_path)
    chunks = chunk_text(text)

    print(f"Total Chunks: {len(chunks)}")

    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(process_chunk, chunks))

    print("\nProcessed Chunks:")
    for result in results:
        print(result)