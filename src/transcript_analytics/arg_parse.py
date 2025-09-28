import argparse

def parse_arguments():
    parser = argparse.ArgumentParser(description="Process a transcript file.")
    parser.add_argument(
        "transcript_file",
        type=str,
        help="The path to the transcript file to be processed",
    )
    parser.add_argument(
        "--min_count_threshold",
        type=int,
        default=10,
        help="The minimum count threshold for word frequency display",
    )
    parser.add_argument(
        "--output_format",
        type=str,
        choices=["text", "json", "markdown", "yaml"],
        default="text",
        help="Output format for the analysis (default: text)",
    )
    return parser.parse_args()
