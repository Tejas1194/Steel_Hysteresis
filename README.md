# Energy lost by mild steel under repeated loading

When steel is pushed and pulled over and over, it does not return all the energy put into it. On a stress-strain graph this shows up as a loop, and the area inside the loop is the energy lost. We tested mild steel at four loads and measured that area.

![Stress-strain loops at four loads](images/loops.png)

Team project for ME 218 Solid Mechanics Lab at IIT Bombay (2023), by Susmit Neogi, Tejas Wandile, Rohan Kumar, Tanuj Agrawal, Saksham Sureka and Moksh Savla.

## Results

| Maximum load (kN) | Peak stress (MPa) | Energy lost in cycle 2 (kJ/m³) |
|---|---|---|
| 5 | 211 | 38.2 |
| 8.5 | 298 | 91.7 |
| 11 | 388 | 200.7 |
| 15 | 527 | 489.6 |

- Three times the load gave about 13 times the energy loss.
- The first cycle always lost the most energy. The loss then dropped over the next few cycles.

![Energy lost in each cycle](images/energy.png)

## Method

1. A testing machine pulled and pushed a 6 mm diameter specimen with a smoothly varying load.
2. Force divided by area gives stress. Displacement divided by length (33.41 mm) gives strain.
3. The shoelace formula gives the area inside each loop.

## Limits

- Strain comes from the machine's displacement reading, which may include some movement in the grips. The true strain in the steel could be smaller.
- Each cycle has only 25 data points, so the smallest loops are the least certain.
- The slides give 44.76 kJ/m³ at 5 kN. The raw data gives 38.2, which is used here. The other three values match the slides.

## Run it

```bash
pip install numpy pandas matplotlib
python hysteresis.py
```

The script prints the table above and redraws both graphs. It combines the separate scripts we wrote for each load during the course.

## Files

| File | What it is |
|---|---|
| `hysteresis.py` | Analysis and graphs |
| `data/` | Force and displacement from the testing machine |
| `docs/slides.pdf` | Presentation |
