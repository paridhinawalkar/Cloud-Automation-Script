import boto3
import logging

logging.basicConfig(
    filename='logs/automation.log',
    level=logging.INFO
)

ec2 = boto3.resource('ec2', region_name='ap-south-1')

try:
    instance = ec2.create_instances(
        ImageId='ami-0d5e7e27578d32e47',
        MinCount=1,
        MaxCount=1,
        InstanceType='t3.micro'
    )

    print("EC2 Instance Created Successfully")
    logging.info("EC2 instance created successfully")

    # Save output to file
    with open("outputs/result.txt", "w") as file:
        file.write("Provisioning Successful")

except boto3.exceptions.Boto3Error as e:
    print("Boto3 Error:", e)
    logging.error(e)

except Exception as e:
    print("General Error:", e)
    logging.error(e)