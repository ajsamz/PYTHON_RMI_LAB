
import Pyro5.api

try:
    registry = Pyro5.api.locate_ns(
        host="127.0.0.1", port=9000
    )

    uri = registry.lookup("laptop")

    with Pyro5.api.Proxy(uri) as laptop:
        laptopName = laptop.getName()
        laptopDescription = laptop.getDescription()
        price = laptop.getPrice()

        print("Name:", laptopName)
        print("Description:", laptopDescription)
        print("Price:", price)

except Exception as e:
    print("Exception in client side:", e)
