import sys
import requests
from bs4 import BeautifulSoup
import re

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
}


def get_page_body(url):
    try:
        
        page = requests.get(url,  headers=HEADERS)
        page.raise_for_status()


        
        soup = BeautifulSoup(page.text, "html.parser")


      
        if soup.body:
            body_text = soup.body.get_text("\n", strip=True)
            
           
        else:
            print("No body content found")
        

    except requests.exceptions.RequestException:
        print("Unable to fetch the webpage. Please check the URL.")
    return body_text

def get_word_freq(text):

    words = re.findall(r'[a-zA-Z0-9]+', text.lower())

    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    return freq

def polynomial_hash(word):

    hash_value = 0

    for i, ch in enumerate(word):
        P=53
        M=2**64
        hash_value = (hash_value + ord(ch) * pow(P, i, M)) % M

    return hash_value

def compute_simhash(freq):

    vector = [0] * 64

    for word, count in freq.items():

        h = polynomial_hash(word)

        for i in range(64):

            bit = (h >> i) & 1

            if bit == 1:
                vector[i] += count
            else:
                vector[i] -= count


    simhash = 0

    for i in range(64):

        if vector[i] > 0:
            simhash |= (1 << i)

    return simhash


def count_common_bits(hash1, hash2):

    xor = hash1 ^ hash2

    different_bits = bin(xor).count('1')

    return 64 - different_bits

if __name__ == "__main__":

    if len(sys.argv) != 3:

        print("Usage:")
        print("python simhash_compare.py URL1 URL2")

        sys.exit()


    url1 = sys.argv[1]
    url2 = sys.argv[2]


    text1 = get_page_body(url1)
    text2 = get_page_body(url2)


    freq1 = get_word_freq(text1)
    freq2 = get_word_freq(text2)


    simhash1 = compute_simhash(freq1)
    simhash2 = compute_simhash(freq2)


    print("Simhash 1:", simhash1)
    print("Simhash 2:", simhash2)


    common = count_common_bits(simhash1, simhash2)

    print("Common bits:", common)
    print("Similarity:", common / 64 * 100, "%")