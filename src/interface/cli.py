import os
from collections.abc import Callable
from importlib import import_module

import click


@click.group(invoke_without_command=True)
@click.pass_context
def mason_cli(ctx):
    """
    Mason CLI: A tool for scaffolding and managing project structures.

    :param ctx: Click context object.
    :return : None
    """
    if ctx.invoked_subcommand is None:
        banner = """
        ╔══════════════════════════════════════════════════════════════════════════════════════╗
        ║                                                                                      ║
        ║     ███╗   ███╗  █████╗  ███████╗  ██████╗  ███╗   ██╗     ██████╗ ██╗     ██╗       ║
        ║     ████╗ ████║ ██╔══██╗ ██╔════╝ ██╔═══██╗ ████╗  ██║    ██╔════╝ ██║     ██║       ║
        ║     ██╔████╔██║ ███████║ ███████╗ ██║   ██║ ██╔██╗ ██║    ██║      ██║     ██║       ║
        ║     ██║╚██╔╝██║ ██╔══██║ ╚════██║ ██║   ██║ ██║╚██╗██║    ██║      ██║     ██║       ║
        ║     ██║ ╚═╝ ██║ ██║  ██║ ███████║ ╚██████╔╝ ██║ ╚████║    ╚██████╗ ███████╗██║       ║
        ║     ╚═╝     ╚═╝ ╚═╝  ╚═╝ ╚══════╝  ╚═════╝  ╚═╝  ╚═══╝     ╚═════╝ ╚══════╝╚═╝       ║
        ║                                                                                      ║
        ║                     ⚡ Build Fast. Code Smart. Deploy Instantly. ⚡                    ║
        ╚══════════════════════════════════════════════════════════════════════════════════════╝
        """
        click.echo(click.style(banner, fg='cyan', bold=True))

        if ctx.command.commands:
            click.echo(click.style("Available commands:", fg='yellow', bold=True))
            for cmd_name in sorted(ctx.command.commands.keys()):
                cmd = ctx.command.commands[cmd_name]
                help_text = cmd.get_short_help_str(limit=50)
                click.echo(f"  {click.style(cmd_name, fg='cyan')} - {help_text}")
        else:
            click.echo(click.style("No commands available yet.", fg='red'))

        click.echo()
        click.echo(f"Use {click.style('mason_cli <command> --help', fg='blue')} for command details.")


commands_dir = os.path.join(os.path.dirname(__file__), 'commands')


def load_commands(commands_dir: str, cli_group: Callable) -> None:
    """Dynamically import and register commands from the commands directory."""
    for filename in os.listdir(commands_dir):
        if filename.endswith('.py') and not filename.startswith('__'):
            module_name = f"mason_cli.src.interface.commands.{filename[:-3]}"
            try:
                module = import_module(module_name)
                if hasattr(module, 'command'):
                    cli_group.add_command(module.command)
            except ImportError as e:
                click.echo(f"Error importing command from {filename}: {e}", err=True)


load_commands(commands_dir, mason_cli)
