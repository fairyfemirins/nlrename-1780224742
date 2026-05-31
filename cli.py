"""
CLI entry point for Natural Language File Renamer.
"""
import click
from nl_renamer import rename_files


@click.command()
@click.argument('files', nargs=-1, type=click.Path(exists=True))
@click.option('--pattern', required=True, help='Natural language pattern (e.g., "today\'s date + original name").')
@click.option('--dry-run', is_flag=True, help='Show what would be renamed without making changes.')
def cli(files, pattern, dry_run):
    """Rename files using natural language instructions."""
    results = rename_files(files, pattern, dry_run)
    for result in results:
        click.echo(result)


if __name__ == '__main__':
    cli()