# A first look at papyrus surfaces while the model is still working

[Explore all 40 fragments](https://aleksandrg11.github.io/papyrus-preview/) · [Download the measurements](https://zenodo.org/records/25803330)

**Aleksandr Gaifi · Vesuvius Challenge · December 2026**

An annotator can check the region roughly 50 seconds earlier in these runs. Only the completed mask should go into the next step. This is surface segmentation, with no claim of reading ink.

## Try it

Download this folder and run `python3 demo.py` with Python 3.10 or later. It runs a tiny synthetic two-stage inference example, checks the full result against a separate reference and verifies the reported measurements using only the standard library. No GPU or scan downloads required. The synthetic example illustrates scheduling. The timings below are from real runs.

| Series | Preview | Full result | What's timed |
|---|---:|---:|---|
| 24 warm runs | 52.76 s | 105.44 s | Local pipeline including I/O |
| 16 additional fragments | 50.00 s earlier on average | reference | Inference only |

A separate preview and full run would require 32 + 64 calls. We reuse the first 32 and restore the original accumulation order, reaching the full result in 64 calls total. In the first series, both stages matched their own stored references. The two stages are different from one another.

**Data and limitations.** ScrollPrize datasets bucket, surfaces/kaggle, 40 distinct fragment IDs. These need not be independent scrolls or unseen by the original model. We used a local conversion of fold 0 of [surface_m7_nnunet](https://huggingface.co/scrollprize/surface_m7_nnunet). No weights, scans or annotations are distributed here. The portable integration uses a tile provider and writes separate preview and final Zarr outputs.

## Where the preview loses quality

On 12 of the 16 additional fragments the preview scored lower. Mean Dice change was −0.001470, paired bootstrap 95% interval [−0.002419, −0.000489]. The lower limit missed the predeclared −0.002 threshold. Dice excludes ignored labels. The plot compares both stages on all 16 fragments.

![Paired results](results.svg)

## Sending the final result

A viewer already has the provisional mask. We try both the packed full mask and its XOR with the preview in the same transposed byte order using zlib level 3. The smaller payload wins. An 80-byte header carries the format, shape and both digests. In five cases sending a full payload was cheaper.

On the 16 reused cases, 4,576,913 bytes including headers versus 5,302,113 bytes for full payloads without headers saved **13.68% on the second transfer**. Each reconstruction matched the final mask. No end-to-end network or adoption claim. This retrospective test used archived predictions. The demo checks the totals, not the original arrays.

Files: measurements.json includes timings in seconds and confusion counts. bytes.json gives fragment ID, update bytes and comparison bytes. The first 24 rows are the initial series. Full inference implementation and model integration are outside this demo. I will release my method under MIT if awarded a prize. Third-party rights remain with their owners.

This is human–AI work. I directed and reviewed the underlying project. AI assisted implementation and analysis. The latest transfer checks were automated.
