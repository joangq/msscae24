# Dynamics matter: A simulation framework to study diffusion processes on a Dynamic Product Space

> We developed a simulation framework to experiment flexibly and robustly with the concept of Product Space (PS) including its extension as a Dynamic Product Space (DPS).
We show that considering the DPS as a macroscopic emergent network property (at the global economy) impacts noticeably the diffusion processes occurring  in the microscopic level (at individual countries), facilitating the production of new products in comparison to the classic (static) PS.

Read the full abstract in the [NetSci-X website](https://cnet.fi.uba.ar/netscix23/abstracts/Dynamics%20matter:%20A%20simulation%20framework%20to%20study%20diffusion%20processes%20on%20a%20Dynamic%20Product%20Space.pdf).

## Installation

You'll need to install `eb-devs` as `pypdevs`, as well as the dependencies from `requirements.txt`.
To install `eb-devs`, go to the `pypdevs/src` folder inside the `eb-devs` submodule and run `python setup.py install`.

## Run instructions

Then, you can run `dynamic_product_space.ipynb`.

## Input data

The script takes a pickle file.
This file must contain a dictionary with the following keys:

- `X_matrices`: dictionary where the keys are year numbers and the values are binary matrices of exports by country
- `countries`: list of country names or codes
- `products`: list of product names or codes. Currently, it's not used by the simulator
- `phi` (optional): proximity matrix between products. If present, the simulator will ignore the X_matrices and the year selected, using directly this matrix instead

## Output metrics

The script generates the following files:
- `pi_vector.csv`: statistics of the distance of countries to every product, in each simulation step (generation) of the simulation (columns: "country", "generation", "p25", "p75", "mean_d")
- `exports.csv`: exports quantity for each country in each simulation step (generation) of the simulation (columns: "country", "generation", "count_exports")
- `exports_history.pkl` (optional, depending on `--exports-history` parameter): full history of country exports in each simulation step, formatted as a list of tuples with (country, generation, exports_vector)
