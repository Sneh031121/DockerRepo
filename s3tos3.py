import json
import boto3

s3_client = boto3.client(
    's3',
    aws_access_key_id='',
    aws_secret_access_key='',
    region_name='ap-south-1' )

bucketname = 'source-bucket1-242680531985-ap-south-1-an'
destination_bucket = 'destination-bucket1-242680531985-ap-south-1-an'


def copy_object_into_destination_bucket(filename):

    response = client.copy_object(
        Bucket='{}'.format(destination_bucket),
        CopySource='/{}'.format(bucketname) + '/{}'.format(filename),
        Key='{}'.format(filename)
    )


def delete_object_from_source_bucket(filename):

    response = client.delete_object(
        Bucket='{}'.format(bucketname),
        Key='{}'.format(filename)
    )


def get_files_from_s3():

    try:
        response = client.list_objects(
            Bucket='{}'.format(bucketname)
        )

        for obj in response.get('Contents', []):

            filename = obj['Key']

            copy_object_into_destination_bucket(filename)

            print("File {} moved successfully".format(filename))

            delete_object_from_source_bucket(filename)

            print("File {} deleted successfully".format(filename))

    except Exception as e:

        print("Error occurred: {}".format(str(e)))


def main():
    get_files_from_s3()


if __name__ == '__main__':
    main()