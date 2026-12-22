# Does an integrated GPU help run a local LLM?

LFM3 on an i5-1235U laptop (8 GB, single RAM stick), Ubuntu, llama.cpp.

**Short answer:** for reading prompts, yes. For writing replies, no.

![results](chart.png)

## Results

Latest run, best thread count for each, in tokens per second (higher is faster).

| Backend | Prompt reading | Reply writing |
|---|---|---|
| CPU | 119.0 | **14.4** |
| Vulkan | **297.3** | 10.3 |
| Hybrid | 227.5 | 11.2 |

- Vulkan read prompts about 2.5x faster than the CPU.
- The CPU wrote replies about 1.4x faster than Vulkan.
- Hybrid (Vulkan with `-ngl 0`) did not beat the CPU at writing.

Estimated from these speeds, Vulkan finishes a job sooner only when the prompt
is more than about 5 times longer than the reply. I did not test this directly.

## How I tested

512 prompt tokens, 128 reply tokens, 3 repeats per setting, using `llama-bench`.

| Backend | Settings |
|---|---|
| CPU | `-dev none -t 2,4,8,10` |
| Vulkan | `-dev Vulkan0 -ngl 99` (default threads) |
| Hybrid | `-dev Vulkan0 -ngl 0 -t 4,8` |

Model file SHA-256: `43a7d09a0e9cba91b63eb7052488b9564569bddfd65754d2e426465e572a7452`

## Run it yourself

Copy `bench.py` into the llama.cpp folder that contains `llama-bench`, then:

```bash
python3 bench.py /path/to/model.gguf
python3 chart.py
```

`chart.py` needs matplotlib.

## Limits

- One laptop and one model.
- Vulkan prompt reading varied from 297 to 478 tokens/s between runs.
- Speeds may differ at other prompt and reply lengths.

## Why I think this happens

Prompt processing handles many tokens at once and is mostly limited by compute,
so the GPU likely helps. Writing a reply produces one token at a time and is
likely limited by memory speed. The CPU and integrated GPU share one RAM stick,
so the GPU gets no extra bandwidth. My tests don't show why Vulkan was slower
than the CPU at writing.

Built with AI help.
