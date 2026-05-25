import os
import pandas as pd
import numpy as np
import pickle


class Metrics:
    def __init__(self):
        self._pi_vectors = []
        self._competitive_exports = []

    def export_metrics(self, dynamic_product_space, big_omega,
                       metrics_folder="metrics", exports_history=False):
        model_type = "dps" if dynamic_product_space == True else "sps"

        pi_vector_stats_df = pd.DataFrame(
            data=[
                (country, generation, np.percentile(pi, 25), np.percentile(pi, 75), pi.mean())
                for (country, generation, pi) in self._pi_vectors],
            columns=["country", "generation", "p25", "p75", "mean_d"],
        )
        pi_vector_stats_df.to_csv(os.path.join(metrics_folder, f"{model_type}-{big_omega}-pi_vector.csv"), index=False)

        exports = pd.DataFrame(
            data=[
                (country, generation, exports.sum())
                for (country, generation, exports) in self._competitive_exports],
            columns=["country", "generation", "count_exports"],
        )
        exports.to_csv(os.path.join(metrics_folder, f"{model_type}-{big_omega}-exports.csv"), index=False)

        if exports_history:
            with open(os.path.join(metrics_folder, f"{model_type}-{big_omega}-exports_history.pkl"), "wb") as out:
                pickle.dump(self._competitive_exports, out)

    def save_pi_vector(self, pi, country, generation):
        self._pi_vectors.append((country, generation, pi))

    def save_competitive_exports(self, exports, country, generation):
        self._competitive_exports.append((country, generation, exports.copy()))
