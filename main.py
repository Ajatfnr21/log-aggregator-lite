#!/usr/bin/env python3
import click
from datetime import datetime
from typing import List, Dict

class LogAggregator:
    def __init__(self):
        self.logs = []
    
    def ingest(self, line: str):
        self.logs.append({"timestamp": datetime.now().isoformat(), "message": line})
    
    def search(self, query: str) -> List[Dict]:
        return [log for log in self.logs if query in log["message"]]

@click.group()
def cli():
    pass

@cli.command()
@click.argument('file')
def ingest(file):
    agg = LogAggregator()
    with open(file) as f:
        for line in f:
            agg.ingest(line)
    print(f"Ingested {len(agg.logs)} logs")

if __name__ == "__main__":
    cli()
