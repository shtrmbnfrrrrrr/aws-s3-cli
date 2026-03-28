from urllib.request import urlopen
import io
from hashlib import md5
from time import localtime
import os
import math
import mimetypes

ALLOWED_MIMETYPES = {"image/jpeg", "image/png", "application/pdf", "text/plain"}


def get_objects(aws_s3_client, bucket_name):
    for key in aws_s3_client.list_objects(Bucket=bucket_name)["Contents"]:
        print(f" {key['Key']}, size: {key['Size']}")

def validate_mimetype(file_path):
    mime_type, _ = mimetypes.guess_type(file_path)
    if mime_type not in ALLOWED_MIMETYPES:
        raise ValueError(f"Invalid mimetype '{mime_type}'. Allowed: {ALLOWED_MIMETYPES}")
    return mime_type


def download_file_and_upload_to_s3(
    aws_s3_client, bucket_name, url, keep_local=False
) -> str:
    file_name = f'image_file_{md5(str(localtime()).encode("utf-8")).hexdigest()}.jpg'
    with urlopen(url) as response:
        content = response.read()
        aws_s3_client.upload_fileobj(
            Fileobj=io.BytesIO(content),
            Bucket=bucket_name,
            ExtraArgs={"ContentType": "image/jpg"},
            Key=file_name,
        )
    if keep_local:
        with open(file_name, mode="wb") as jpg_file:
            jpg_file.write(content)

    # public URL
    return "https://s3-{0}.amazonaws.com/{1}/{2}".format(
        "us-west-2", bucket_name, file_name
    )


def upload_file(s3_client, file_path, bucket_name, validate_mime=False):
    if validate_mime:
        validate_mimetype(file_path)
    file_name = os.path.basename(file_path)
    s3_client.upload_file(file_path, bucket_name, file_name)
    print(f"Uploaded {file_name} to {bucket_name}")


def upload_file_obj(aws_s3_client, filename, bucket_name):
    with open(filename, "rb") as file:
        aws_s3_client.upload_fileobj(file, bucket_name, "hello_obj.txt")


def upload_file_put(aws_s3_client, filename, bucket_name):
    with open(filename, "rb") as file:
        aws_s3_client.put_object(
            Bucket=bucket_name, Key="hello_put.txt", Body=file.read()
        )

def upload_large_file(s3_client, file_path, bucket_name, validate_mime=False, chunk_size_mb=5):
    if validate_mime:
        validate_mimetype(file_path)

    file_name = os.path.basename(file_path)
    file_size = os.path.getsize(file_path)
    chunk_size = chunk_size_mb * 1024 * 1024
    total_parts = math.ceil(file_size / chunk_size)

    mpu = s3_client.create_multipart_upload(Bucket=bucket_name, Key=file_name)
    upload_id = mpu["UploadId"]
    parts = []

    try:
        with open(file_path, "rb") as f:
            for part_number in range(1, total_parts + 1):
                data = f.read(chunk_size)
                response = s3_client.upload_part(
                    Bucket=bucket_name,
                    Key=file_name,
                    UploadId=upload_id,
                    PartNumber=part_number,
                    Body=data,
                )
                parts.append({"PartNumber": part_number, "ETag": response["ETag"]})
                print(f"  Uploaded part {part_number}/{total_parts}")

        s3_client.complete_multipart_upload(
            Bucket=bucket_name,
            Key=file_name,
            UploadId=upload_id,
            MultipartUpload={"Parts": parts},
        )
        print(f"Large file '{file_name}' uploaded successfully to {bucket_name}")

    except Exception as e:
        s3_client.abort_multipart_upload(Bucket=bucket_name, Key=file_name, UploadId=upload_id)
        raise e
    
    
def delete_object(s3_client, bucket_name, object_key):
    s3_client.delete_object(Bucket=bucket_name, Key=object_key)
    print(f"Deleted '{object_key}' from '{bucket_name}'")