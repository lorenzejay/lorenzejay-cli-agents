import click
from cli_agent.flow import CodingAgentFlow
from cli_agent.utils.memory_manager import MemoryManager
import asyncio

@click.group()
def cli():
    """CLI Coding Agent"""
    pass

@cli.command()
@click.argument('task')
def start(task):
    """Start a new coding task"""
    flow = CodingAgentFlow(user_input=task)
    flow.kickoff()

@cli.group()
def memory():
    """Manage memories"""
    pass

@memory.command(name='list')
def list_memories():
    """List all memories"""
    manager = MemoryManager()
    memories = manager.list_memories()
    if not memories:
        click.echo("No memories found.")
    else:
        for mem in memories:
            click.echo(mem)

@memory.command(name='add')
@click.argument('name')
@click.argument('content')
def add_memory(name, content):
    """Add a new memory"""
    manager = MemoryManager()
    manager.add_memory(name, content)
    click.echo(f"Memory '{name}' added.")

if __name__ == '__main__':
    cli()
