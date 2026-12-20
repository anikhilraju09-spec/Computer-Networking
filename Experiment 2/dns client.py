import socket

HOST = "127.0.0.1"
PORT = 5000

# Accept and validate domain name before connecting
domain = input("Enter domain name: ").strip()
if not domain:
    print("Error: Domain name cannot be empty.")
    exit(1)

try:
    # Create a TCP socket safely using a context manager
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        # Connect to DNS server
        client_socket.connect((HOST, PORT))

        # Send domain name to server
        client_socket.sendall(domain.encode("utf-8"))

        # Receive IP address from server
        response = client_socket.recv(4096).decode("utf-8")
        print("\nDNS Resolution Result:")
        print(response)

except ConnectionRefusedError:
    print("Error: DNS Server is not running.")
except OSError as error:
    print("Network error:", error)