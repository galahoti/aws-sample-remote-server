# aws-mcp-server

A Model Context Protocol (MCP) server exposing arithmetic and greeting tools via streamable-http transport.

## Features

### Tools
- **add_numbers(a, b)**: Add two numbers and return their sum
- **multiply_numbers(a, b)**: Multiply two numbers and return their product
- **greet_user(name)**: Generate a friendly greeting message

### Resources
- **server-info**: Returns server metadata including name, version, and available tools

## Installation

```cmd
pip install -e .
```

## Usage

Start the server:

```cmd
python main.py
```

By default, the server listens on `127.0.0.1:8000`. Configure via environment variables:

```cmd
set MCP_HOST=0.0.0.0
set MCP_PORT=9000
python main.py
```

## Requirements

- Python >= 3.13
- fastmcp >= 2.13.0.2

## Transport

The server uses **streamable-http** transport, making it accessible as a remote MCP server for compatible clients.