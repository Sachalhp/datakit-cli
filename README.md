# datakit-cli
A basic cli, allowing the user to convert CSV and json files, to extract data from files and to calculate values.

## Current fonctions
### convert
#### Description
This function can convert a CSV file to a json file or a json file to a CSV file.

#### Arguments
- `input_file` is the file to convert
- `output_file` is the file returned

#### Usage examples
```bash
$ datakit convert file1.csv file2.json
```
`file2.json` will now contain a json version of `file1.csv`.

### filter
#### Description
This function will return all the lines in a CSV file where the values of the specified column validate the condition.

#### Options
- `--file <filename>` to precise the file
- `--col <column>`to precise the column
- `--op <operator>` to specify the operation
- `--val <value>` to specify the value for the operation
- `--output` to create a file with the result of the search

#### Usage examples
```bash
$ datakit filter --file gamestats.csv --col points --op ">=" --val 5
```
All the lines in `gamestats.csv` containing more or equal than 5 in the column `points` will be returned in the terminal.
No new file will be created.

### aggregate
#### Description
This function will return the sum or the average of the numeric values from a column, in a CSV file.

#### Options
- `--file <filename>` to precise the file
- `--col <column>`to precise the column
- `--op <operator>` to specify the operation (`sum` or `avg`)

#### Usage examples
```bash
$ datakit aggregate --file cities.csv --col citizens --op avg
```
The average of the numeric values in the column `citizens` from the file `cities.csv` will be returned in the terminal.
