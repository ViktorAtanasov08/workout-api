# Workout API

## Where it would sit in AWS

    Internet
       |
    Internet gateway
       |
    VPC
      AZ eu-north-1a            AZ eu-north-1b
      Public:  API              Public:  API
      Private: Postgres (main)  Private: Postgres (standby)

Public subnets route 0.0.0.0/0 to the internet gateway.
Private subnets have no route to the internet.


AWS estimate: about $12.20 a month (t3.micro, 8 GB disk, public IP)