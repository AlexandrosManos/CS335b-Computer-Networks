# HY335B - Network Monitoring Tool (Mini Internet Project)

**University of Crete | Computer Networks | Spring 2025**

This repository contains the solution for **Question 2.5** of the HY335B Mini Internet Project. It is a custom network monitoring tool implemented in Python that measures network performance characteristics within an Autonomous System (AS).

## Overview

The goal of this tool is to monitor two major network indicators between a group of hosts:
1.  **Latency** (Round-Trip Time)
2.  **Number of Hops** (Intermediate routers)

The application follows a **Client-Server architecture** using **TCP sockets** for communication and data exchange. It orchestrates distributed measurements where a client triggers a group of servers to execute `ping` and `traceroute` commands against each other.

## Project Structure

* **`client.py`**: The orchestrator. It parses the configuration, triggers the servers, receives measurement results, and maps IPs back to router names.
* **`server.py`**: The agent running on end-hosts. It listens for triggers, performs network measurements (`ping`/`traceroute`), and sends data back to the client.
* **`config.txt`**: A configuration file mapping Hostnames to IP addresses (and Router names to interface IPs).

## How It Works

1.  **Initialization**: The `client.py` reads the `config.txt` to translate the requested Hostnames into IP addresses.
2.  **Triggering**: The client connects to the target hosts (running `server.py`) via TCP and sends them a list of target IPs.
3.  **Measurement**:
    * The servers execute `ping` to measure latency.
    * The servers execute `traceroute` to record the path and hop count.
4.  **Reporting**: Servers send the raw data back to the client.
5.  **Analysis**: The client translates the raw IPs from the traceroute path back to Router Names (using the config) and displays the final results (Latency, Hops, Path).
