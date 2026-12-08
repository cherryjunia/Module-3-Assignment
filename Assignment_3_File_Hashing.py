import hashlib
import argparse
import json
from pathlib import Path

# Function to compute the hash of a file
def compute_file_hash(file_path, hash_algorithm = "sha256"):
    try:

        hasher = hashlib.new(hash_algorithm)

        with open(file_path, 'rb') as f:

            while chunk := f.read(4096):

                hasher.update(chunk)

        return hasher.hexdigest()
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found")
        return None
    
    except PermissionError:
        print(f"Permission Denied for '{file_path}'.")
        return None

    except Exception as e:
        print(f"Unexpected Error: {e}")
        return None

# Function to save File Hashes.
def save_file_hash(file_path, algorithm, hash_value):

    hashes_file = Path("hashed.json")

    if hashes_file.exists():

        with open(hashes_file, "r") as file:
            hashed = json.load(file)

    else:
        hashed = {}

    hashed[str(file_path)] = {
        "algorithm" : algorithm,
        "hash" : hash_value
    }

    try:

        with open(hashes_file, "w") as file:
            json.dump(hashed, file, indent=3)

        print("Hash has been saved Successfully")
        return True
    except Exception as e:
        print(f"Failed to save hash: {e}")
        return False



# Function to compare hashes.
def compare_hashes(file_path):

    hashes_file = Path("hashed.json")

    if not hashes_file.exists():
        print("No saved hash found, File empty")
        return

    try:

        with open(hashes_file, "r") as file:
            hashed = json.load(file)
    except json.JSONDecodeError:
        print("Error Hashed.json contains invalid JSON")
        return False

    if str(file_path) not in hashed:
        print("This Files hash does not exist, use argument --save first to save it then run command again with --compare")
        return

    saved_data = hashed[str(file_path)]

    algorithm = saved_data["algorithm"]
    saved_hash = saved_data["hash"]

    current_hash = compute_file_hash(file_path, algorithm)

    if current_hash == saved_hash:
        print("Success, File hashes match")

    else:
        print("Warning, File hashes do not match")


# Argument Configuration.
parser = argparse.ArgumentParser(
    description= "Generate and Compare File Hashes"
)

parser.add_argument("file", help="Path to the File")
parser.add_argument("--algorithm", default="sha256", choices=sorted(hashlib.algorithms_available), help="Hashing Algorithm (Default: sha256)" )
parser.add_argument("--print", action="store_true", help="Print Generated Hash")
parser.add_argument("--save", action="store_true", help="Saves Generated Hash")
parser.add_argument("--compare", action="store_true", help="Compares file and saved hash")

args = parser.parse_args()

# Resolve File
file_path = Path(args.file).resolve()

#Check If File exist
if not file_path.exists():
    parser.error("Specified file does not exist")

# Compare File Hash
if args.compare:
    if compare_hashes(file_path):
        raise SystemExit(0)
    else:
        raise SystemExit(1)

# Generate the file Hash
hash_value = compute_file_hash(file_path, args.algorithm)

if hash_value is None:
    raise SystemExit(1)


# Print the Hash
if args.print:
    print(f"Hash : {hash_value}")

# Save the hash
if args.save:
    if not save_file_hash(file_path, args.algorithm, hash_value):
        raise SystemExit(1)


# Print Default if no argument is used.
if not args.print and not args.save:
    print(f"Hash : {hash_value}")
