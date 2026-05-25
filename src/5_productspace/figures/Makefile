all: figure1a/.done figure1b-time.png figure2-omegas.png

figure1a/.done: ../experiments/sps-0.55/exports_history.pkl ../experiments/dps-0.55/exports_history.pkl figure1a-networks.py
	cd ../ && python3 -m figures.figure1a-networks && touch figures/figure1a/.done

figure1b-time.png: ../experiments/.dps-vs-sps figure1b-time.py
	python3 figure1b-time.py

figure2-omegas.png: ../experiments/.dps-vs-sps figure2-omegas.py
	python3 figure2-omegas.py

../experiments/sps-0.55/exports_history.pkl ../experiments/dps-0.55/exports_history.pkl .dps-vs-sps:
	make -C ../experiments
