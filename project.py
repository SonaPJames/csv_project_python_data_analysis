import csv

def read_csv_fieldnames(filename, separator, quote):
    """
    Inputs:
      filename  - name of CSV file
      separator - character that separates fields
      quote     - character used to optionally quote fields
    Output:
      A list of strings corresponding to the field names in
      the given CSV file.
    """
    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=separator, quotechar=quote)
        return reader.fieldnames
# print(read_csv_fieldnames("table1.csv", ",", '"'))
# print(read_csv_fieldnames("table2.csv", ",", '"'))
# print(read_csv_fieldnames("table3.csv", ",", '"'))
# print(read_csv_fieldnames("table4.csv", ",", '"'))
# print(read_csv_fieldnames("table5.csv", ",", '"'))
# print(read_csv_fieldnames("table6.csv", ",", '"'))
# print(read_csv_fieldnames("table7.csv", ",", '"'))
def read_csv_as_list_dict(filename, separator, quote):
    """
    Inputs:
      filename  - name of CSV file
      separator - character that separates fields
      quote     - character used to optionally quote fields
    Output:
      Returns a list of dictionaries where each item in the list
      corresponds to a row in the CSV file.  The dictionaries in the
      list map the field names to the field values for that row.
    """
    table=[]
    with open(filename,newline='') as csvfile:
        reader=csv.DictReader(csvfile,delimiter=separator,quotechar=quote)
        for row in reader:
            table.append(dict(row))
    return table
# print(read_csv_as_list_dict("table1.csv", ",", '"'))
# print(read_csv_as_list_dict("table2.csv", ",", '"'))
# print(read_csv_as_list_dict("table3.csv", ",", '"'))
# print(read_csv_as_list_dict("table4.csv", ",", '"'))
# print(read_csv_as_list_dict("table5.csv", ",", '"'))
# print(read_csv_as_list_dict("table6.csv", ",", '"'))
# print(read_csv_as_list_dict("table7.csv", ",", '"'))
# import csv

def read_csv_as_nested_dict(filename, keyfield, separator, quote):
    """
    Inputs:
      filename  - name of CSV file
      keyfield  - field to use as key for rows
      separator - character that separates fields
      quote     - character used to optionally quote fields
    Output:
      Returns a dictionary of dictionaries where the outer dictionary
      maps the value in the key_field to the corresponding row in the
      CSV file. The inner dictionaries map the field names to the
      field values for that row.
    """
    table = {}

    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile, delimiter=separator, quotechar=quote)

        for row in reader:
            key = row[keyfield]          # pick the key field value
            table[key] = dict(row)       # store the row dictionary

    return table
# print(read_csv_as_nested_dict("table1.csv","Field1",",",'"'))
import csv

def write_csv_from_list_dict(filename, table, fieldnames, separator, quote):
    """
    Inputs:
      filename   - name of CSV file
      table      - list of dictionaries containing the table to write
      fieldnames - list of strings corresponding to the field names in order
      separator  - character that separates fields
      quote      - character used to optionally quote fields
    Output:
      Writes the table to a CSV file with the name filename, using the
      given fieldnames.  The CSV file should use the given separator and
      quote characters.  All non-numeric fields will be quoted.
    """

    with open(filename, "w", newline="") as csvfile:
        writer = csv.DictWriter(
            csvfile,
            fieldnames=fieldnames,
            delimiter=separator,
            quotechar=quote,
            quoting=csv.QUOTE_NONNUMERIC   # quote only non-numeric fields
        )

        writer.writeheader()

        for row in table:
            writer.writerow(row)
pass


