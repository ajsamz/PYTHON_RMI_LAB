
import Pyro5.api
from product import Product

try:
    print("Server is booting....")

    daemon = Pyro5.api.Daemon(host="127.0.0.1")
    registry = Pyro5.api.locate_ns(host="127.0.0.1", port=9000)

    p1 = Product("Laptop", "Lenovo laptop", 800000.0)
    p2 = Product("Mobile", "MI 9 mobile", 24000.0)
    p3 = Product("Bag", "Branded bag", 800.0)
    p4 = Product("Charger", "MI Charger", 230.0)

    stub1 = daemon.register(p1)
    stub2 = daemon.register(p2)
    stub3 = daemon.register(p3)
    stub4 = daemon.register(p4)

    registry.register("laptop", stub1)
    registry.register("ram", stub2)
    registry.register("bag", stub3)
    registry.register("charger", stub4)

    print("Products registered successfully!")
    print("Registered products:")
    print("- laptop")
    print("- ram")
    print("- bag")
    print("- charger")
    print("Server is running and waiting for client requests...")

    daemon.requestLoop()

except Exception as e:
    print("Server error:", e)
