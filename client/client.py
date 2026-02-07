import requests

NODES = [
    "http://localhost:5001",
    "http://localhost:5002",
    "http://localhost:5003"
]

def write(key, value):
    success = 0

    for node in NODES:
        try:
            res = requests.put(
                f"{node}/put",
                json={"key": key, "value": value},
                timeout=2
            )

            if res.status_code == 200:
                success += 1

        except:
            print(f"{node} not responding")

    print(f"successful on {success}/{len(NODES)} nodes")

def read(key):
    for node in NODES:
        try:
            res = requests.get(
                f"{node}/get",
                params={"key": key},
                timeout=2
            )

            if res.status_code == 200:
                print(res.json())
                return
            
        except:
            pass

    print("No node available")

if __name__ == "__main__":
    write("objective", "distributed systems")
    read("objective")
