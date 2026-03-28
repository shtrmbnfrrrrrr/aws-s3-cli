def get_bucket_versioning(s3_client, bucket_name):
    response = s3_client.get_bucket_versioning(Bucket=bucket_name)
    status = response.get("Status", "Disabled")
    print(f"Versioning for '{bucket_name}': {status}")


def get_file_versions(s3_client, bucket_name, object_key):
    response = s3_client.list_object_versions(Bucket=bucket_name, Prefix=object_key)
    versions = response.get("Versions", [])

    if not versions:
        print(f"No versions found for '{object_key}'")
        return

    print(f"Found {len(versions)} version(s) for '{object_key}':")
    for i, v in enumerate(versions):
        print(f"  [{i+1}] VersionId: {v['VersionId']} | Created: {v['LastModified']}")


def restore_previous_version(s3_client, bucket_name, object_key):
    response = s3_client.list_object_versions(Bucket=bucket_name, Prefix=object_key)
    versions = response.get("Versions", [])

    if len(versions) < 2:
        print("No previous version to restore.")
        return

    # versions are sorted newest first
    previous_version = versions[1]
    version_id = previous_version["VersionId"]

    # copy previous version as new current version
    s3_client.copy_object(
        Bucket=bucket_name,
        CopySource={"Bucket": bucket_name, "Key": object_key, "VersionId": version_id},
        Key=object_key,
    )
    print(f"Restored version '{version_id}' as the new version of '{object_key}'")