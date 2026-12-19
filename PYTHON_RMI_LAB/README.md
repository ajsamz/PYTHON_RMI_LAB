
# Python RMI Lab Using Pyro5

## Project Overview

This project demonstrates the conversion of a Java Remote Method Invocation (RMI) application into a Python-based distributed system using Pyro5 (Python Remote Objects). It allows a client to remotely access product information from a server.

## Objective

To analyze a multi-file Java RMI project and translate its core architecture into an equivalent Python-based distributed system using Pyro5.

## Project Structure

- product.py - Defines the Product class and remote methods.
- server.py - Creates and registers product objects.
- client.py - Retrieves product information through remote method calls.
- README.md - Contains project documentation and instructions.

## Requirements

- Python 3
- Pyro5
- Visual Studio Code (optional)

## Installation

Install Pyro5 using the following command:

    python -m pip install Pyro5

## How to Run the Project

### Step 1: Start the Name Server

Open the first terminal and execute:

    python -m Pyro5.nameserver -n 127.0.0.1 -p 9000

### Step 2: Start the Server

Open a second terminal and execute:

    python server.py

Keep the Name Server and Server terminals running.

### Step 3: Run the Client

Open a third terminal and execute:

    python client.py

## Expected Server Output

    Server is booting....
    Products registered successfully!
    Registered products:
    - laptop
    - ram
    - bag
    - charger
    Server is running and waiting for client requests...

## Expected Client Output

    Name: Laptop
    Description: Lenovo laptop
    Price: 800000.0

## Java RMI and Python Pyro5 Comparison

| Java RMI | Python Pyro5 |
| --- | --- |
| Remote Interface | Exposed Product Class |
| RMI Registry | Pyro5 Name Server |
| Remote Object Stub | Pyro5 Proxy |
| registry.bind() | registry.register() |
| registry.lookup() | registry.lookup() |

## Conclusion

The Java RMI application was successfully converted into a Python-based distributed system using Pyro5. The client successfully retrieved product information from the remote server, demonstrating remote object registration, communication, and method invocation.
