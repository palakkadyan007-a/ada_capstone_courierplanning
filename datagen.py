import random
from models import Parcel


def make_parcels(n, num_nodes, seed=7, max_weight=12):
    rng = random.Random(seed)
    return [Parcel(i + 1, rng.randint(1, max_weight), rng.randint(1, 5),
                   round(rng.uniform(1, 24), 1), rng.randint(1, num_nodes - 1))
            for i in range(n)]
