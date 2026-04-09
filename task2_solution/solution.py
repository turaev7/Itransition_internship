import os
import hashlib


def calculate_file_hash(file_path):
    hasher = hashlib.sha3_256()

    with open(file_path, "rb") as file:
        data = file.read()
        hasher.update(data)

    return hasher.hexdigest()


def calculate_sorting_key(hash_string):
    product = 1

    for character in hash_string:
        value = int(character, 16)
        product *= (value + 1)

    return product


def main():
    email = "durbekturayev007@gmail.com".lower()
    folder_path = "."

    hashes = []

    for file_name in os.listdir(folder_path):
        if file_name.endswith(".data"):
            file_path = os.path.join(folder_path, file_name)

            file_hash = calculate_file_hash(file_path)
            hashes.append(file_hash)

    print("Total files processed:", len(hashes))

    # sort hashes using custom rule
    hashes.sort(key=calculate_sorting_key)

    # join hashes without separator
    joined_hashes = "".join(hashes)

    # concatenate with email
    final_string = joined_hashes + email

    # final SHA3-256 hash
    final_hash = hashlib.sha3_256(final_string.encode()).hexdigest()

    print("\nFINAL RESULT:")
    print(final_hash)


if __name__ == "__main__":
    main()