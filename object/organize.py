from collections import defaultdict

def organize_objects_by_extension(s3_client, bucket_name):
    response = s3_client.list_objects_v2(Bucket=bucket_name)
    objects = response.get("Contents", [])

    if not objects:
        print("Bucket is empty.")
        return

    counts = defaultdict(int)

    for obj in objects:
        key = obj["Key"]

        # skip already organized files (already in a folder)
        if "/" in key:
            print(f"Skipping '{key}' (already in a folder)")
            continue

        ext = key.rsplit(".", 1)[-1].lower() if "." in key else "no_extension"
        destination = f"{ext}/{key}"

        s3_client.copy_object(
            Bucket=bucket_name,
            CopySource={"Bucket": bucket_name, "Key": key},
            Key=destination,
        )
        s3_client.delete_object(Bucket=bucket_name, Key=key)

        counts[ext] += 1
        print(f"Moved '{key}' → '{destination}'")

    print("\nSummary:")
    for ext, count in counts.items():
        print(f"  {ext} - {count}")