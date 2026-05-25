import pickle

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
import json

from src.models.product_space import exports_to_phi


class ProductSpaceGraph:
    def __init__(self, file):
        exports_history = pickle.load(open(file, "rb"))
        self.exports_by_generation = pd.DataFrame(exports_history,
                                                  columns=["country", "generation", "exports"]) \
                                       .set_index(["generation", "country"]).sort_index()
        self.exports_by_country = pd.DataFrame(exports_history,
                                               columns=["country", "generation", "exports"]) \
                                    .set_index(["country", "generation"]).sort_index()

    def X_by_generation(self, generation):
        return np.stack(self.exports_by_generation.loc[generation].unstack().to_numpy()).T

    def product_discovery(self, country):
        # Change binary lists to integers with the number of simulation steps
        number_exports = self.exports_by_country.loc[country].exports * (self.exports_by_country.loc[country].index + 1)
        # Then take the minimum simulation time in which the product was already developed
        # The minimum is 0 iff the product was never exported by that country
        return pd.DataFrame(number_exports.to_list()).replace({'0': np.nan, 0: np.nan}).min() - 1

    def mst(self):
        phi_0 = exports_to_phi(self.X_by_generation(0))
        mst = nx.maximum_spanning_tree(nx.from_numpy_array(phi_0))
        G = nx.compose(mst, nx.from_numpy_array(1* (phi_0 > 0.55)))
        G.remove_edges_from(nx.selfloop_edges(G))
        return G

    def plot(self, country, title=None, figsize=(12, 10), node_size=20, show_t0=True, end_time=4, labels=None):
        plt.figure(figsize=figsize)

        color_dict = {
            0: "green" if show_t0 else "gainsboro",
            1: "greenyellow",
            2: "yellow",
            3: "orange",
            4: "red"
        }

        def select_color(value):
            return color_dict.get(value, "gainsboro") if value <= end_time else "gainsboro"

        G = self.mst()

        nx.draw(G, pos=nx.kamada_kawai_layout(G),
                node_size=node_size, edge_color='gainsboro',
                node_color=self.product_discovery(country).apply(select_color))

        if title:
            plt.title(title)

    def export(self, filename):
        color_dict = {
            0: "green",
            1: "greenyellow",
            2: "yellow",
            3: "orange",
            4: "red"
        }

        def select_color(value):
            return color_dict.get(value, "gainsboro")
        with open(filename, "w") as f:
            data = nx.node_link_data(self.mst())
            data["colors"] = {
                country[0]: self.product_discovery(country[0]).apply(select_color).tolist()
                for country in self.exports_by_country.index
            }

            sitc_names = json.load(open("data/sitc_rev2.json"))["results"]
            sitc_names = {res["id"]: res["text"] for res in sitc_names}
            data["products"] = list(map(lambda p: sitc_names[p] if p in sitc_names.keys() else f"{p} - Unknown",
                                        pickle.load(open("data/original_data.pkl", "rb"))["products"]))
            json.dump(data, f)
