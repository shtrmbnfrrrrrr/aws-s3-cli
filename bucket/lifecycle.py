def set_lifecycle_policy(s3_client, bucket_name):
    lifecycle_config = {
        "Rules": [
            {
                "ID": "Delete after 120 days",
                "Status": "Enabled",
                "Filter": {"Prefix": ""},
                "Expiration": {"Days": 120},
            }
        ]
    }
    s3_client.put_bucket_lifecycle_configuration(
        Bucket=bucket_name,
        LifecycleConfiguration=lifecycle_config,
    )
    print(f"Lifecycle policy set: objects will be deleted after 120 days")