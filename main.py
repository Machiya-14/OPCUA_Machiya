from opcua import Client
import sys


def main():
    endpoint = sys.argv[1] if len(sys.argv) > 1 else "opc.tcp://localhost:4840"
    client = Client(endpoint)
    try:
        client.connect()
        print("Connected to", endpoint)
        root = client.get_root_node()
        print("Root node:", root)
        try:
            children = root.get_children()
            print(f"Root children count: {len(children)}")
        except Exception as e:
            print("Could not list root children:", e)
    except Exception as e:
        print("Connection error:", e)
    finally:
        try:
            client.disconnect()
        except Exception:
            pass


if __name__ == "__main__":
    main()
