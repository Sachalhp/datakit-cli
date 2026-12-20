# datakit-cli
A basic cli, allowing the user to convert CSV and json files, to extract data from files and to calculate values.

## Current fonctions
### convert
#### Description
This function can convert a CSV file to a json file or a json file to a CSV file.

#### Arguments
Two arguments are mandatory:
- `input_file` is the file to convert
- `output_file` is the file returned

#### Usage examples:
```bash
$ datakit convert file1.csv file2.json
```
`file2` will now contain a json version of `file1.csv`.
