import os
from .arg_parse import parse_arguments
from .constants import word_blacklist
from .llm import analyze_transcript
from .output_format import format_as_str, format_as_json, format_as_markdown
from dotenv import load_dotenv

load_dotenv()


def main():
    args = parse_arguments()

    with open(args.transcript_file, "r") as file:
        transcript_content = file.read()

        # Count the frequency of each word
        word_count = {}
        for word in transcript_content.split():
            word = word.lower().strip(
                "?.!,"
            )  # Convert to lowercase and strip punctuation
            if word in word_blacklist:
                continue
            if word in word_count:
                word_count[word] += 1
            else:
                word_count[word] = 1

    # Display the word frequencies sorted by count in descending order
    for word, count in sorted(
        word_count.items(), key=lambda item: item[1], reverse=True
    ):
        if count > args.min_count_threshold:
            print(f"{word} ({count}): {'#' * count}")

    # Analyze the transcript and format the output
    analysis = analyze_transcript(transcript_content, word_count)
    
    # Format the analysis based on the chosen output format
    if args.output_format == "json":
        formatted_output = format_as_json(analysis)
        file_extension = ".json"
    elif args.output_format == "markdown":
        formatted_output = format_as_markdown(analysis)
        file_extension = ".md"
    else:  # text format
        formatted_output = format_as_str(analysis)
        file_extension = ".txt"
    
    # Print the formatted output
    print(f"\n{formatted_output}")
    
    # Save to file with proper extension
    base_filename = os.path.splitext(os.path.basename(args.transcript_file))[0]
    output_filename = f"{base_filename}_analysis{file_extension}"
    
    with open(output_filename, "w") as output_file:
        output_file.write(formatted_output)
    
    print(f"\nAnalysis saved to: {output_filename}")


if __name__ == "__main__":
    main()
