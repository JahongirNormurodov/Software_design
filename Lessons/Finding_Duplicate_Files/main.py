### finding dublicate files with use of  O(n**2)
import sys


## program below takes a list of filenames from the command line, finds duplicates, and prints the matches

### duplicate fayylarni topish algoritmlari

def finding_duplicate_files(filename):
    matches = []
    for right in filename:
        for left in filename:
            if same_byte(right, left):
                matches.append(right)
    return matches

if __name__ == '__main__':
    dublicates = finding_duplicate_files(sys.argv[1:])
    for (left, right) in dublicates:
        print(left, right)

def same_byte(left_name, right_name):
    left_bytes = open(left_name, 'rb').read()
    right_bytes = open(right_name, 'rb').read()
    return left_bytes == right_bytes


### this code is okay but it has a problem every code identical itself
### every match of different files reported twice

def finding_duplicate_files(filename):
    matches = []
    for i_left in range(len(filename)): ### file name
        left = filename[i_left]   ### take the index of value
        for i_right in range(i_left):
            right = filename[i_right]
            if same_byte(left, right):
                matches.append(right)
    return matches

#### Hashing the files _________Hashing the files
### built in hash functionlar

def naive_hash(data):
    return sum(data) % 13

example = bytes("hashing", "utf-8")
for i in range(1, len(example)+1):
    substring = example[:i]
    hashes = naive_hash(substring)
    print(f"{hash} {substring}")



def find_groups(filenames):
    groups = {}
    for fn in filenames:
        data = open(fn, "rb").read()
        hash_code = naive_hash(data)
        if hash_code not in groups:
            groups[hash_code] = set()
        groups[hash_code].add(fn)
    return groups

groups = find_groups(sys.argv[1:])
for filenames in groups.values():
    duplicates = finding_duplicate_files(list(filenames))
    for (left, right) in duplicates:
        print(left, right)




















