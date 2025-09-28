import matplotlib.pyplot as plt


def word_count_bar_chart(threshold_word_count: dict):
    """Display a horizontal bar chart of word counts, sorted in descending order."""
    if not threshold_word_count:
        print("No words to display in chart.")
        return
    
    # Sort words by count in descending order
    sorted_words = sorted(threshold_word_count.items(), key=lambda item: item[1], reverse=True)
    
    words = [item[0] for item in sorted_words]
    counts = [item[1] for item in sorted_words]
    
    # Create horizontal bar chart
    plt.figure(figsize=(10, max(6, len(words) * 0.4)))
    plt.barh(words, counts)
    plt.xlabel('Word Count')
    plt.ylabel('Words')
    plt.title('Word Frequency Analysis')
    plt.gca().invert_yaxis()  # Show highest counts at the top
    plt.tight_layout()
    plt.show()
