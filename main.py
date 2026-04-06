"""
CLI Entry Point — Startup Due Diligence Crew
Usage:
    python main.py --pdf ./sample_decks/example.pdf --startup "AcmeTech AI"
    python main.py --pdf ./sample_decks/example.pdf --startup "AcmeTech AI" --provider gemini
"""
import argparse
import sys
import os

from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()


def main():
    parser = argparse.ArgumentParser(
        description="Startup Due Diligence Crew — AI-powered VC pre-screening"
    )
    parser.add_argument(
        "--pdf",
        required=True,
        help="Path to the startup pitch deck PDF",
    )
    parser.add_argument(
        "--startup",
        required=True,
        help="Startup name (for report header)",
    )
    parser.add_argument(
        "--provider",
        choices=["ollama", "gemini"],
        default=None,
        help="LLM provider override (default: reads from .env)",
    )
    parser.add_argument(
        "--output-dir",
        default="./outputs",
        help="Directory to save the investment memo (default: ./outputs)",
    )

    args = parser.parse_args()

    # Validate PDF exists
    if not os.path.exists(args.pdf):
        console.print(f"[red]ERROR: PDF not found at: {args.pdf}[/red]")
        sys.exit(1)

    console.print(Panel.fit(
        Text.from_markup(
            f"[bold cyan]Startup Due Diligence Crew[/bold cyan]\n"
            f"[white]Startup:[/white] [yellow]{args.startup}[/yellow]\n"
            f"[white]PDF:[/white] [yellow]{args.pdf}[/yellow]\n"
            f"[white]Process:[/white] [green]CrewAI Hierarchical[/green]\n"
            f"[white]Agents:[/white] Manager + Market + Financial + Tech + Risk"
        ),
        title="[bold]Day 16 — Agent Build Series[/bold]",
        border_style="cyan",
    ))

    from src.crew import run_diligence

    result = run_diligence(
        pdf_path=args.pdf,
        startup_name=args.startup,
        llm_provider=args.provider,
        output_dir=args.output_dir,
    )

    console.print(Panel.fit(
        Text.from_markup(
            f"[bold green]✅ Due Diligence Complete![/bold green]\n\n"
            f"[white]Duration:[/white] [yellow]{result['duration_seconds']:.1f}s "
            f"({result['duration_seconds']/60:.1f} min)[/yellow]\n"
            f"[white]Memo saved to:[/white] [cyan]{result['output_path']}[/cyan]"
        ),
        title="[bold]Results[/bold]",
        border_style="green",
    ))

    # Print the memo to console
    console.print("\n[bold cyan]─── INVESTMENT MEMO ───[/bold cyan]\n")
    console.print(result["memo"])


if __name__ == "__main__":
    main()
