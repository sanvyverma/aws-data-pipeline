import boto3
import csv
import io

s3 = boto3.client('s3')

# values considered missing
INVALID_VALUES = ["", "null", "NULL", "NaN", "nan", "None"]


def clean_value(value):
    """
    Standard cleaning function
    """
    if value is None:
        return None

    value = value.strip()

    if value in INVALID_VALUES:
        return None

    return value


def lambda_handler(event, context):

    # -------- GET FILE INFO --------
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    print(f"Processing file: {key}")

    # -------- READ FILE FROM S3 --------
    response = s3.get_object(Bucket=bucket, Key=key)
    content = response['Body'].read().decode('utf-8')

    input_buffer = io.StringIO(content)
    reader = csv.DictReader(input_buffer)

    # -------- OUTPUT BUFFER --------
    output_buffer = io.StringIO()

    fieldnames = reader.fieldnames + ['content_category']
    writer = csv.DictWriter(output_buffer, fieldnames=fieldnames)

    writer.writeheader()

    # -------- PROCESS ROWS --------
    for row in reader:

        # Clean all columns
        cleaned_row = {}
        for k, v in row.items():
            cleaned_row[k] = clean_value(v)

        # Skip rows with no country (optional but recommended)
        if not cleaned_row.get("country"):
            continue

        # -------- TRANSFORMATION --------
        if cleaned_row.get('type') == 'Movie':
            cleaned_row['content_category'] = 'Film'
        else:
            cleaned_row['content_category'] = 'Series'

        writer.writerow(cleaned_row)

    # -------- SAVE PROCESSED FILE --------
    output_key = key.replace("raw/", "processed/processed_")

    s3.put_object(
        Bucket=bucket,
        Key=output_key,
        Body=output_buffer.getvalue(),
        ContentType='text/csv'
    )

    print(f"File written to {output_key}")

    return {
        "statusCode": 200,
        "body": "Processing complete"
    }