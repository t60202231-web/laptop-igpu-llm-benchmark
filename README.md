# Does an integrated GPU help run a local LLM?

LFM3 on an i5-1235U laptop (8 GB, single RAM stick), Ubuntu, llama.cpp.

**Short answer:** for reading long prompts, yes. For writing replies, no.

![results](chart.png)

## How I tested
512 prompt tokens, 128 reply tokens, 3 repeats per setting.

## Limits
One laptop, one model. Vulkan prompt reading varied from 297 to 478
tokens/s between runs.

## Why I think this happens

Prompt reading (tokenization) is a compute-heavy task that benefits from the GPU's parallel processing power, allowing it to process multiple tokens simultaneously. Reply writing (token generation) is instead limited by memory bandwidth — since the CPU and integrated GPU share the same RAM stick, the GPU has no bandwidth advantage. The integrated GPU also lacks dedicated VRAM, so it must constantly swap data with system RAM, adding overhead during generation.

Built with AI help.