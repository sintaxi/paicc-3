import json
import yaml
from .data_types import TranscriptAnalysis


def format_as_str(transcript: TranscriptAnalysis) -> str:
    """Format transcript analysis as plain text string."""
    output = []
    output.append("Transcript Analysis:")
    output.append(f"Quick Summary: {transcript.quick_summary}")
    output.append("Bullet Point Highlights:")
    for highlight in transcript.bullet_point_highlights:
        output.append(f"- {highlight}")
    output.append(f"Sentiment Analysis: {transcript.sentiment_analysis}")
    output.append("Keywords:")
    for keyword in transcript.keywords:
        output.append(f"- {keyword}")
    return "\n".join(output)


def format_as_json(transcript: TranscriptAnalysis) -> str:
    """Format transcript analysis as JSON string."""
    return transcript.model_dump_json(indent=2)


def format_as_yaml(transcript: TranscriptAnalysis) -> str:
    """Format transcript analysis as YAML string."""
    return yaml.dump(transcript.model_dump(), default_flow_style=False, indent=2)


def format_as_markdown(transcript: TranscriptAnalysis) -> str:
    """Format transcript analysis as Markdown string."""
    output = []
    output.append("# Transcript Analysis")
    output.append("")
    output.append("## Quick Summary")
    output.append(transcript.quick_summary)
    output.append("")
    output.append("## Bullet Point Highlights")
    for highlight in transcript.bullet_point_highlights:
        output.append(f"- {highlight}")
    output.append("")
    output.append("## Sentiment Analysis")
    output.append(transcript.sentiment_analysis)
    output.append("")
    output.append("## Keywords")
    for keyword in transcript.keywords:
        output.append(f"- {keyword}")
    return "\n".join(output)
