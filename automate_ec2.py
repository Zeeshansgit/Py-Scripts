import boto3

#Create an EC2 client
ec2 = boto3.client("ec2" , region_name="ap-south-1")
print("Creating a new EC2 instance...")

response = ec2.run_instances(
    ImageId="ami-01a00762f46d584a1",
    InstanceType="t3.micro",
    MinCount=1,
    MaxCount=1,
    KeyName="DevOps-key",
    SecurityGroupIds=["sg-0a1b2c3d4e5f6g7h8"],
    SubnetId="subnet-0a1b2c3d4e5f6g7h8",
    TagSpecifications=[
        {
            'ResourceType': 'instance',
            'Tags': [
                {
                    'Key': 'Name',
                    'Value': 'MyInstance'
                },
            ]
        },
    ]
)

print("Instance ID:", response['Instances'][0]['InstanceId'])