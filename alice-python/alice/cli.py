from alice.greetings import hello, goodbye

import click

@click.group()
def cli():
    pass

@cli.command(name="hello")
@click.option('--name', prompt='Your name', help='The person to greet.')
def hello_cli(name: str):
    hello(name)

@cli.command(name="bye")
@click.option('--name', prompt='Your name', help='The person to say goodbye to.')
def bye_cli(name: str):
    goodbye(name)


if __name__ == "__main__":
    cli()