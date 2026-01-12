import nltk
import re
import string  
# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

#input text
text = ("My name is HTMD. My name is HTMD."
        "My email is htmd805@gmail.com. I am in class LA2302.")
print("ORIGINAL TEXT:\n", text)
print("-" * 60)

#Tokenization
tokens = word_tokenize(text)
print("TOKENS:\n", tokens)
print("-" *60)

#Lowercasing
lower_tokens = [token.lower() for token in tokens]
print("LOWERCASES TOKENS:\n", lower_tokens)
print("-" * 60)

#Stopword Removal
stop_words = set(stopwords.word('english'))


      


