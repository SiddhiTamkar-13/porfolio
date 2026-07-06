from nltk.tokenize import sent_tokenize
from collections import Counter

text = """
Artificial intelligence is transforming the world.
It is used in healthcare, education, and business.
AI systems analyze large amounts of data efficiently.
"""

sentences = sent_tokenize(text)
words = text.lower().split()

word_freq = Counter(words)
sentence_scores = {}

for sentence in sentences:
    for word in sentence.lower().split():
        if word in word_freq:
            sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_freq[word]

summary = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:2]

print("SUMMARY:")
for s in summary:
    print("-", s)
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from collections import defaultdict
import nltk

# Run only once if needed
# nltk.download('punkt')
# nltk.download('stopwords')

print("TEXT SUMMARIZATION TOOL\n")

# Step 1: Take input text
text = input("Enter the text to summarize:\n")

# Step 2: Sentence tokenization
sentences = sent_tokenize(text)

# Step 3: Word tokenization
words = word_tokenize(text.lower())

# Step 4: Remove stopwords
stop_words = set(stopwords.words("english"))
filtered_words = [word for word in words if word.isalnum() and word not in stop_words]

# Step 5: Word frequency
word_freq = defaultdict(int)
for word in filtered_words:
    word_freq[word] += 1

# Step 6: Sentence scoring
sentence_scores = defaultdict(int)
for sentence in sentences:
    for word in word_tokenize(sentence.lower()):
        if word in word_freq:
            sentence_scores[sentence] += word_freq[word]

# Step 7: Generate summary (top 30%)
summary_length = max(1, int(len(sentences) * 0.3))
summary = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:summary_length]

print("\nSUMMARY:\n")
for sentence in summary:
    print(sentence)
