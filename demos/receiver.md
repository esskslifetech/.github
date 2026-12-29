# 402 fewer flags. Only two seconds less audio.

A practical listening exercise from **ESS KS Life Tech** using [Jovian Pattern Engine](https://github.com/esskslifetech/jovian-pattern-engine).

**[Download the interactive classroom lab](https://github.com/esskslifetech/.github/raw/refs/heads/main/demos/Jovian-lab.html)** and open the saved HTML file in your browser. Move the slider to see which timestamps disappear. The exercise runs offline with embedded data and requires no Python installation. [Inspect the code](Jovian-lab.html).

Open the [Radio JOVE multimedia library](https://radiojove.gsfc.nasa.gov/library/multimedia/) and choose the University of Florida Astronomy sequence of Jovian radio emissions. Start at low volume. Compare **02:00–02:06** with **04:00–04:06**. Which excerpt would you spend more time reviewing if you discarded every candidate under 200 milliseconds?

## What the timestamps show

In the first excerpt, 92 flags disappear but the remaining flags still cover the same 5.93 seconds. In the second, dropping 52 flags removes about 0.92 seconds of coverage. Several candidates can occupy the same time, even if they describe different frequencies.

| Start in MP3 | Candidates, all → filtered | Seconds covered, all → filtered |
| --- | ---: | ---: |
| 00:00 | 51 → 24 | 2.43 → 1.96 |
| 01:00 | 40 → 27 | 2.71 → 2.71 |
| 02:00 | 229 → 137 | 5.93 → 5.93 |
| 03:00 | 36 → 13 | 1.54 → 0.96 |
| 04:00 | 78 → 26 | 3.75 → 2.84 |
| 05:00 | 188 → 121 | 5.93 → 5.93 |
| 06:00 | 9 → 3 | 0.75 → 0.75 |
| 07:00 | 233 → 111 | 5.93 → 5.93 |
| **48 seconds sampled** | **864 → 462** | **28.97 → 27.01** |

**For a listening queue**, merge touching or overlapping time intervals before deciding what to play. The full list collapses into 37 intervals without dropping any flagged audio. The filtered list has 22 intervals. [See the listening guide](listening.csv) for absolute start and end times in seconds. Use rows with minimum_ms equal to 0 to retain even brief events.

Coverage measures the duration of the union of the intervals. Actual review time depends on replay, context and the listener. Merging ignores frequency and can combine unrelated events. Use the [original candidates](receiver-results.csv) for timing details. Counts include repeated intervals. Totals use unrounded durations before display.

## Repeat the exercise

1. Download [ufsamples.mp3](https://radiojove.gsfc.nasa.gov/library/multimedia/audio/ufsamples.mp3) from the source. This is a curated sequence. No event-level truth labels were used, so these results cannot identify individual Jupiter bursts or measure accuracy.
2. Set up [the tested revision](https://github.com/esskslifetech/jovian-pattern-engine/tree/122c3182ace2e22e33c0b3980b1eca00a778cd93) with its python directory on PYTHONPATH. Tested with Python 3.12, SoundFile 0.13.1, NumPy 2.2.6 and SciPy 1.14.0.
3. In a fresh folder run [receiver_test.py](receiver_test.py) with `python receiver_test.py ufsamples.mp3`. The script checks the file hash, averages stereo channels and analyzes the first six seconds of each minute independently. Separate normalization and boundaries can change the results relative to one continuous run.
4. Run [listen.py](listen.py) with `python listen.py` to merge the exported timestamps. This step uses only standard Python and also works with the published candidate CSV.

Source audio courtesy of University of Florida Astronomy via NASA's Radio JOVE library. This independent exercise has no implied endorsement.

[More experiments and project inquiries](../README.md)
