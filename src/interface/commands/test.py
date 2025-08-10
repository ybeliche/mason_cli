import click


@click.command(name="test")
def command():
    click.echo("Test command executed!")
