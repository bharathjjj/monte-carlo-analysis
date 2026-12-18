# monte-carlo-analysis

Seeded tolerance analysis of an RC low-pass filter using a synthetic component model.

Sample independent resistor and capacitor variations from bounded uniform tolerances.
Compute the cutoff distribution, quantiles and yield for a target frequency interval.

```sh
python3 tool.py --samples 10000 --seed 42
```

The model is instructional and does not represent a foundry PDK or actual process distribution.

## Development

Python 3.9+. Run `python3 -m unittest discover -s tests -v`.

This is a newly developed independent portfolio example using synthetic engineering data.
