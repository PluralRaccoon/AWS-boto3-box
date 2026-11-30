import boto3
import pprint
import io
import csv

client = boto3.client('s3')

bucket_names: list[str] = client.list_buckets().get('Buckets')
new_bucket_name: str = 'polvos-magicos'

print(bucket_names)

# Create if not exists
if bucket_names == [] or new_bucket_name not in bucket_names[0]['Name']:
    response = client.create_bucket(
        Bucket=new_bucket_name,
        CreateBucketConfiguration={
            'LocationConstraint': 'us-east-2'
        }
    )
    print(f"The bucket {new_bucket_name}, has been created")
    pprint.pprint(response)
else:
    print(f"The bucket {new_bucket_name}, already exist.")

# upload another file
file_path = 'data/orders.csv'
file_name = 'orders.csv'

client.upload_file(Filename=file_path, Bucket=new_bucket_name, Key=file_name)

print(f"File {file_name} uploaded sucessfully")

file_path = 'data/wallpaper.jpg'
file_name = 'wallpaper.jpg'

client.upload_file(Filename=file_path, Bucket=new_bucket_name, Key=file_name)
print(f"File {file_name} uploaded sucessfully")

# getting all objects from bucket before deleting
response = client.list_objects(
    Bucket=new_bucket_name,
    Delimiter=','
)

objs_to_delete: list[str] = [response['Key'] for response in response['Contents']]

# deleting objects from bucket
for obj in objs_to_delete:
    response = client.delete_objects(
        Bucket=new_bucket_name,
        Delete={
            'Objects': [
                {
                    'Key': obj
                },
            ]
        }
    )