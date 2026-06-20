from Address import Address


class Mailing:
    def __init__(self, to_Address: Address, from_Address: Address,
                 cost, track: str):
        self.to_Address = to_Address
        self.from_Address = from_Address
        self.cost = cost
        self.track = track
