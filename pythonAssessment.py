"""
Summative Lab: Analyze a News Article
A Python program to analyze news articles and extract valuable insights.

Author: Your Name
Date: February 17, 2026
"""


def count_specific_word(text, search_word):
    """
    Count the number of occurrences of a specific word in the text.
    
    Args:
        text (str): The text to search through
        search_word (str): The word to search for
    
    Returns:
        int: The count of occurrences (0 if no matches found)
    """
    # Edge case: return 0 if text or search_word is empty
    if not text or not search_word:
        return 0
    
    # Convert both to lowercase for case-insensitive matching
    text_lower = text.lower()
    search_lower = search_word.lower()
    
    # Remove punctuation by replacing with spaces
    for char in ".,!?;:\"'()[]{}":
        text_lower = text_lower.replace(char, " ")
    
    # Split text into individual words
    words = text_lower.split()
    
    # Count occurrences using a for loop
    count = 0
    for word in words:
        if word == search_lower:
            count += 1
    
    return count


def identify_most_common_word(text):
    """
    Identify the most common word in the text.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        str: The most common word, or None if text is empty
    """
    # Edge case: return None if text is empty
    if not text or text.strip() == "":
        return None
    
    # Convert to lowercase for consistent counting
    text_lower = text.lower()
    
    # Remove punctuation
    for char in ".,!?;:\"'()[]{}":
        text_lower = text_lower.replace(char, " ")
    
    # Split into words
    words = text_lower.split()
    
    # Edge case: return None if no words found
    if not words:
        return None
    
    # Count word frequencies using a dictionary
    word_counts = {}
    
    # For loop to count each word
    for word in words:
        if word in word_counts:
            word_counts[word] = word_counts[word] + 1
        else:
            word_counts[word] = 1
    
    # Find the most common word
    most_common_word = None
    highest_count = 0
    
    # For loop to find the word with highest count
    for word in word_counts:
        if word_counts[word] > highest_count:
            highest_count = word_counts[word]
            most_common_word = word
    
    return most_common_word


def calculate_average_word_length(text):
    """
    Calculate the average length of words in the text.
    Excludes punctuation marks and special characters.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        float: The average word length (0.0 if text is empty)
    """
    # Edge case: return 0.0 if text is empty
    if not text or text.strip() == "":
        return 0.0
    
    # Convert to lowercase
    text_lower = text.lower()
    
    # Remove punctuation and numbers
    for char in ".,!?;:\"'()[]{}0123456789":
        text_lower = text_lower.replace(char, " ")
    
    # Split into words
    words = text_lower.split()
    
    # Filter to keep only alphabetic words
    clean_words = []
    for word in words:
        # Check if word contains only letters
        is_alphabetic = True
        for char in word:
            if not (char >= 'a' and char <= 'z'):
                is_alphabetic = False
                break
        
        # Add to clean_words if alphabetic and not empty
        if is_alphabetic and len(word) > 0:
            clean_words.append(word)
    
    # Edge case: return 0.0 if no clean words found
    if not clean_words:
        return 0.0
    
    # Calculate total length using a for loop
    total_length = 0
    word_count = 0
    
    for word in clean_words:
        total_length += len(word)
        word_count += 1
    
    # Calculate and return average
    if word_count > 0:
        return total_length / word_count
    else:
        return 0.0


def count_paragraphs(text):
    """
    Count the number of paragraphs in the text.
    Paragraphs are defined by empty lines between blocks of text.
    
    Args:
        text (str): The text to analyze
    
    Returns:
        int: The number of paragraphs (1 if text is empty)
    """
    # Edge case: return 1 if text is empty
    if not text or text.strip() == "":
        return 1
    
    # Split by newlines
    lines = text.split('\n')
    
    # Count paragraph transitions
    paragraph_count = 0
    in_paragraph = False
    
    # For loop to count paragraphs
    for line in lines:
        if line.strip() != "":  # Non-empty line (part of a paragraph)
            if not in_paragraph:
                paragraph_count += 1
                in_paragraph = True
        else:  # Empty line (paragraph separator)
            in_paragraph = False
    
    # Return at least 1
    if paragraph_count > 0:
        return paragraph_count
    else:
        return 1


def count_sentences(text):
    """
    Count the number of sentences in the text.
    Sentences are defined by punctuation marks (., !, ?).
    
    Args:
        text (str): The text to analyze
    
    Returns:
        int: The number of sentences (1 if text is empty)
    """
    # Edge case: return 1 if text is empty
    if not text or text.strip() == "":
        return 1
    
    # Count sentence-ending punctuation
    sentence_count = 0
    
    # For loop to count sentence endings
    for char in text:
        if char == '.' or char == '!' or char == '?':
            sentence_count += 1
    
    # Return at least 1
    if sentence_count > 0:
        return sentence_count
    else:
        return 1


def read_article_from_file(filename):
    """
    Read the contents of a text file.
    
    Args:
        filename (str): Path to the file
    
    Returns:
        str: Contents of the file
    """
    try:
        file = open(filename, 'r')
        content = file.read()
        file.close()
        return content
    except:
        print("Error: File '" + filename + "' not found.")
        return ""


def main():
    """
    Main function to run the news article analysis.
    """
    print("=" * 60)
    print("NEWS ARTICLE ANALYZER")
    print("=" * 60)
    
    # Read the article from file
    article_filename = "news_article.txt"
    article_text = read_article_from_file(article_filename)
    
    # If file reading fails, exit
    if not article_text:
        print("\nPlease create 'news_article.txt' in the same directory.")
        return
    
    # Display article preview
    print("\nArticle Preview:")
    print("-" * 60)
    preview_length = 200
    if len(article_text) > preview_length:
        print(article_text[:preview_length] + "...")
    else:
        print(article_text)
    print("-" * 60)
    
    # Task 1: Count specific word
    print("\n1. COUNT SPECIFIC WORD")
    print("-" * 60)
    search_word = "the"
    word_count = count_specific_word(article_text, search_word)
    print("The word '" + search_word + "' appears " + str(word_count) + " times in the article.")
    
    # While loop demonstration (required by rubric)
    print("\nSearching for multiple words:")
    words_to_search = ["ACME", "Apple", "technology"]
    index = 0
    while index < len(words_to_search):
        word = words_to_search[index]
        count = count_specific_word(article_text, word)
        print("  - '" + word + "': " + str(count) + " occurrences")
        index += 1
    
    # Task 2: Identify most common word
    print("\n2. MOST COMMON WORD")
    print("-" * 60)
    most_common = identify_most_common_word(article_text)
    if most_common:
        print("The most common word is: '" + most_common + "'")
    else:
        print("No common word found.")
    
    # Task 3: Calculate average word length
    print("\n3. AVERAGE WORD LENGTH")
    print("-" * 60)
    avg_length = calculate_average_word_length(article_text)
    print("The average word length is: " + str(round(avg_length, 2)) + " characters")
    
    # Task 4: Count paragraphs
    print("\n4. PARAGRAPH COUNT")
    print("-" * 60)
    paragraph_count = count_paragraphs(article_text)
    print("The article contains " + str(paragraph_count) + " paragraph(s).")
    
    # Task 5: Count sentences
    print("\n5. SENTENCE COUNT")
    print("-" * 60)
    sentence_count = count_sentences(article_text)
    print("The article contains " + str(sentence_count) + " sentence(s).")
    
    # Summary
    print("\n" + "=" * 60)
    print("ANALYSIS SUMMARY")
    print("=" * 60)
    print("Total Paragraphs: " + str(paragraph_count))
    print("Total Sentences: " + str(sentence_count))
    print("Most Common Word: " + str(most_common))
    print("Average Word Length: " + str(round(avg_length, 2)) + " characters")
    print("'" + search_word + "' Count: " + str(word_count))
    print("=" * 60)


# Run the program
if __name__ == "__main__":
    main()