import typer
from typing import Annotated
from rich import print
import json
import csv
import os
import operator

app = typer.Typer()


@app.command()
def hello():
    """Vérifie que l'installation fonctionne."""
    print("Hello! [purple]datakit[/purple] est installé correctement.")


@app.command()
def convert(
    input_file: str = typer.Argument(..., help="Fichier d'entrée (.csv ou .json)"),
    output_file: str = typer.Argument(..., help="Fichier de sortie (.csv ou .json)"),
):
    """Convertit un fichier CSV en JSON ou un fichier JSON en CSV."""
    ext_in = os.path.splitext(input_file)[1].lower()
    ext_out = os.path.splitext(output_file)[1].lower()

    if ext_in == ".csv" and ext_out == ".json":
        with open(input_file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = list(reader)
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"[green]Converti[/green] {input_file} → {output_file} ({len(data)} lignes)")

    elif ext_in == ".json" and ext_out == ".csv":
        with open(input_file, encoding="utf-8") as f:
            data = json.load(f)
        if not data:
            print("[yellow]Le fichier JSON est vide.[/yellow]")
            raise typer.Exit()
        keys = data[0].keys() if isinstance(data[0], dict) else []
        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)
        print(f"[green]Converti[/green] {input_file} → {output_file} ({len(data)} lignes)")
    else:
        print("[red]Seules les conversions CSV → JSON et JSON → CSV sont supportées.[/red]")
        raise typer.Exit(code=1)


@app.command()
def filter(
    file: Annotated[str, typer.Option(help="path of the file")] = "",
    col: Annotated[str, typer.Option(help="column you want to extract data from")] = "",
    op: Annotated[str, typer.Option(help="condition operator")] = "",
    val: Annotated[str, typer.Option(help="value for the condition")] = 0,
    output: Annotated[bool, typer.Option(help="create a file with the result")] = False
):
    """renvoie les lignes pour lesquelles la colonne spécifiée vérifie la condition"""
    operations = {
    ">": operator.gt,
    "<": operator.lt,
    ">=": operator.ge,
    "<=": operator.le,
    "==": operator.eq,
    "!=": operator.ne
}
    if not file or not col or not op:
        print("[red]Missing data or arguments.[/red]")
    else:
        # check si le fichier est bien en csv
        if os.path.splitext(file)[1].lower() != ".csv":
            print(f"{file} is a non-supported file.")
        else:
            try:
                with open(file, newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    data = list(reader)
                    if not data:
                        print("[red]empty file[/red]")

                    else:
                        columns = list(data[0].keys())
                        ncol = len(columns)
                        if col not in columns:
                            print("[red]Wrong column.[/red]")
                        else:
                            valops = [">", "<", ">=", "<=", "==", "!="]
                            if op not in valops:
                                print("[red]Unknown operator.[/red]")
                            else:
                                try:
                                    value = float(val)
                                except ValueError:
                                    value = val
                                if value != val:
                                    for row in data:
                                        if operations[op](float(row[col]), value):
                                            for i in range(ncol-1):
                                                print(f"{columns[i]}={row[columns[i]]}", end=", ")
                                            print(f"{columns[-1]}={row[columns[-1]]}")
                                else:
                                    for row in data:
                                        if operations[op](row[col], value):
                                            for i in range(ncol-1):
                                                print(f"{columns[i]}={row[columns[i]]}", end=", ")
                                            print(f"{columns[-1]}={row[columns[-1]]}")
                                if output:
                                    with open("datakit_result.txt", "w", encoding="utf-8") as frtrn:
                                        if value != val:
                                            for row in data:
                                                if operations[op](float(row[col]), value):
                                                    frtrn.write(str(row))
                                                    frtrn.write("\n")
                                        else:
                                            for row in data:
                                                if operations[op](row[col], val):
                                                    frtrn.write(str(row))
                                                    frtrn.write("\n")
            except FileNotFoundError:
                print(f"[red]No such file {file}[/red]")


@app.command()
def aggregate(
        file: Annotated[str, typer.Option(help="path of the file")] = "",
        col: Annotated[str, typer.Option(help="column to analyse")] = "",
        op: Annotated[str, typer.Option(help="sum for sum or avg for average")] = ""
):
    if not file or not col or not op:
        print("[red]Missing files or arguments.[/red]")
    else:
        if os.path.splitext(file)[1].lower() != ".csv":
            print(f"{file} is a non-supported file.")
        else:
            try:
                with open(file, newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    data = list(reader)
                    if not data:
                        print("[red]empty file[/red]")
                    else:
                        columns = list(data[0].keys())
                        if col not in columns:
                            print("[red]Wrong column.[/red]")
                        else:
                            if op == "sum":
                                x = 0
                                for row in data:
                                    try:
                                        value = float(row[col])
                                        x += value
                                    except:
                                        pass
                                print(f"Sum: {x}")
                            elif op == "avg":
                                x = 0
                                i = 0
                                for row in data:
                                    try:
                                        value = float(row[col])
                                        x += value
                                        i += 1
                                    except:
                                        pass
                                avg = x/i
                                print(f"Avg: {avg:.2f}")
                            else:
                                print("[red]Unknown operator.[/red]")
                        print("[purple]Note: some values could have been ignored if they are not numeric.[/purple]")

            except FileNotFoundError:
                print(f"[red]No such file {file}[/red]")


if __name__ == "__main__":
    app()
