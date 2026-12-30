# ESS KS Life Tech

[Try the offline radio lab](https://github.com/esskslifetech/.github/blob/main/demos/receiver.md) · [Check audio sync](https://github.com/esskslifetech/.github#try-the-audio-sync-test) · [Propose a sponsored experiment](https://github.com/esskslifetech/.github/issues/new?title=Sponsored%20experiment&body=Question%20to%20test%3A%20%0AWho%20would%20use%20the%20result%3A%20%0ADesired%20public%20output%3A%20)

GitHub proposals are public. Include only the question and desired output. Keep personal details and private files out of issues.

## Hire ESS KS Life Tech

Watch the examples and message the guardian-owned Fiverr account before ordering. Use a non-sensitive sample. Keep files, messages and payments on Fiverr.

| Service | Basic package |
| --- | --- |
| [Fix audio sync](https://www.fiverr.com/ks123_/fix-a-constant-audio-delay-in-your-short-mp4-video) | One MP4 up to 60 seconds with a constant offset of up to one second |
| [Turn a clip into a pencil sketch](https://www.fiverr.com/ks123_/turn-your-short-video-into-a-pencil-sketch-animation) | Up to 15 seconds, with the original audio |
| [Add styled English captions](https://www.fiverr.com/ks123_/burn-styled-english-captions-into-your-video-from-an-srt-file) | Up to 60 seconds from your timed SRT |
| [Automate a file or spreadsheet task](https://www.fiverr.com/ks123_/automate-repetitive-file-and-spreadsheet-tasks-with-python) | One action on one file type, with Python source and instructions. [Download Excel workbook](https://github.com/esskslifetech/.github/raw/refs/heads/main/demos/Weekly-sales.xlsx) · [Offline calculator](https://github.com/esskslifetech/.github/raw/refs/heads/main/demos/Stationery.html) (right-click and save as `Stationery.html`) · [Try the Excel-to-PDF sales demo](demos/sales-report.md) |

## Can the total match while an invoice is missing?

Both fictional files have four rows and total ₹2,000. One ₹500 invoice is missing and another appears twice. The checker compares invoice IDs and amounts to show which rows need attention.

[Download the offline invoice checker](https://github.com/esskslifetech/.github/raw/refs/heads/main/demos/Export-check.html) (right-click and save as `Export-check.html`) · [Inspect the source](https://github.com/esskslifetech/.github/blob/main/demos/Export-check.html)

Open the saved file in a browser. Try **Swapped amounts** and **Corrected export**, or edit the fictional rows. The comparison runs on your device.

## Can you spot a quarter-second delay?

A clip can have equal audio and video durations and still sound wrong. In this two-second test, the screen flashes at 1.00 s and the tone arrives at 1.24 s. Play both clips, then check the timestamps.

## Try the audio sync test

Download [sync_test.py](demos/sync_test.py) into an empty directory. With Python 3 and FFmpeg on your path, run `python sync_test.py`. The script makes both clips locally. Start at low volume.

| Generated clip | Measured audio delay | Within one frame at 25 fps? |
| --- | ---: | --- |
| late.mp4 | 240 ms | No |
| fixed.mp4 | 0 ms | Yes |

The script corrects a known constant offset and checks the decoded flash and tone. Gradual drift or clips without reference markers need a separate test.

**For video teams** · A paid pilot can cover one reproducible export problem, a corrected example and a repeatable check for your next render. [Describe your workflow](https://github.com/esskslifetech/.github/issues/new?title=Video%20pilot&body=Editing%20or%20export%20tool%3A%20%0AWhat%20goes%20wrong%3A%20%0AWhat%20would%20count%20as%20fixed%3A%20%0A%0APublic%20issue.%20No%20personal%20details%20or%20private%20files.)

## What does an unknown signal look like?

[See the spectrogram](https://www.youtube.com/post/UgkxV9ErNUdB-k3mblt4t40y1S_nKMR-8ll4) · [Watch the 20-second overview](https://youtube.com/shorts/oDk8JPGvkWg)

Three descending tones were mixed into six seconds of noise. [Jovian Pattern Engine](https://github.com/esskslifetech/jovian-pattern-engine) flagged all three and labeled each one **Unknown**. Detection and classification are separate steps. This synthetic example doesn't estimate accuracy on telescope data.

To reproduce it, install the [tested JPE revision](https://github.com/esskslifetech/jovian-pattern-engine/tree/122c3182ace2e22e33c0b3980b1eca00a778cd93) dependencies, including NumPy, SoundFile and Matplotlib. Put the checkout's `python` folder on PYTHONPATH. Run [Jovian-test.py](demos/Jovian-test.py) in an empty folder with `python Jovian-test.py`. Look in `jovian-results` for the chart and CSV.

**For astronomy clubs and educators** · A paid pilot can include setup, a labeled spectrogram and a CSV of candidate times for a sample recording. [Discuss a sample report](https://github.com/esskslifetech/.github/issues/new?title=Astronomy%20pilot&body=File%20format%3A%20%0ARecording%20length%3A%20%0AWhat%20you%20want%20to%20measure%3A%20%0A%0APublic%20issue.%20No%20personal%20details%20or%20private%20files.)

## What happens when the tones disappear?

Five six-second noise-only clips produced **843 candidate detections** in total, ranging from 67 to 261 per clip. This detector can flag noise. A candidate needs independent review before anyone interprets it as a signal.

| Noise standard deviation | Candidates with tones | Tone windows hit | Extra candidates | Noise alone |
| --- | ---: | ---: | ---: | ---: |
| 0.003 | 15 | 15/15 | 0 | 843 |
| 0.03 | 15 | 15/15 | 0 | 843 |
| 0.1 | 26 | 15/15 | 11 | 843 |
| 0.3 | 367 | 15/15 | 352 | 843 |

Each row reuses the same five Gaussian noise seeds, scaled before mixing. JPE normalizes each file. A hit only requires a candidate midpoint inside a tone's 0.8-second window. Dense detections can hit every window by chance. Extra candidates include duplicates. These figures do not establish classification accuracy.

[Run the test](demos/noise_test.py) in a fresh directory with the JPE setup above · [Inspect all 40 results](demos/noise-results.csv). Rechecked with Python 3.12, NumPy 2.2.6 and SciPy 1.14.0.

## Can 200 milliseconds tame the noise?

On ten fresh six-second noise clips, discarding candidates shorter than 200 ms cut the count from **1,403 to 409**. That still leaves nearly seven candidates per second. The filter also missed a tone window in the loudest noise.

| Noise standard deviation | Noise alone, before → after | Extra candidates with tones, before → after | Tone windows hit, before → after |
| --- | ---: | ---: | ---: |
| 0.03 | 1,403 → 409 | 0 → 0 | 30 → 30 |
| 0.1 | 1,403 → 409 | 28 → 0 | 30 → 30 |
| 0.3 | 1,403 → 409 | 755 → 144 | 30 → 29 |

[Run duration_test.py](demos/duration_test.py) with the same setup as above · [Check the paired results](demos/duration-results.csv)

Seeds 100 through 109 generate ten new noise tracks, reused at each scale. Each file is analyzed once, then the duration rule is applied to the output. The rule favors our long synthetic sweeps and could discard short real bursts. It is an experiment only. The default engine is unchanged.

## How much audio would you actually review?

[Try the Radio JOVE listening exercise](demos/receiver.md). On eight excerpts from a University of Florida sample sequence, filtering out 402 candidates reduced the total audio covered by just 1.96 seconds. Explore the overlapping timestamps and build a listening queue with standard Python.

## Sponsor a public demonstration

Could a detector distinguish short bursts from interference in labeled receiver audio? A club or lab could help test this with a recording cleared for publication. [Propose a sponsored experiment](https://github.com/esskslifetech/.github/issues/new?title=Sponsored%20experiment&body=Question%20to%20test%3A%20%0AWho%20would%20use%20the%20result%3A%20%0ADesired%20public%20output%3A%20).

**GitHub project inquiries open public issues.** Share only a technical summary. Keep personal details, payment information and private media out of the issue. An inquiry carries no commitment.
