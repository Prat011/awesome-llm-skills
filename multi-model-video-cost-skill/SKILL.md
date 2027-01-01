---
name: multi-model-video-cost-skill
description: Estimate a batch of text requests, images or video clips from a supplied rate card. Use when someone asks how many jobs fit a budget, whether cache hits change the answer, or why a per-second quote differs from a clip price.
---

Will this batch fit?
====================

Use the numbers supplied. Work offline. Never ask for an API key.

Pin the quote
--------------------

Keep the source and date, currency, billing unit, model, price tier and media settings next to each rate. Check that the requested duration and resolution qualify. A starting rate is not a quote for an unsupported setting. If a required rate is missing, name it and leave the affected total open.

Count billable units
--------------------

- For text, select the tier using the rate card's length rule before splitting tokens. For a rate per million, one call costs `((input - hits) * input_rate + hits * hit_rate + output * output_rate) / 1000000`. Here input includes hits. Reject negative counts and hits above input. Handle writes using their own billing rule. Count the same tokens only once unless the tariff specifies a surcharge. If the hit count or rate is unknown, show a no-hit scenario rather than assuming reads are free.
- For images, multiply the requested output count by the price for that size and quality. A request can return several images.
- For video billed by time, multiply the billable seconds by the rate for that resolution. Apply the provider's minimum or rounding rule first. If the rate card quotes a whole clip, use that quote once. Check audio and reference-video fees separately.

Group identical requests. Keep full precision until the billing rules call for rounding. Within one currency, sum each group's unit price times its count, then add fixed fees. If the user asks for capacity, subtract fixed costs and reserved retries before dividing by the per-job cost. If the balance is negative, state the shortfall. Otherwise round down to a whole job, then check the next job too. Do not divide by zero.

Will 1,000 calls fit a ten-dollar budget?
--------------------

A developer plans 1,000 calls with 2,000 input tokens and 500 output tokens each. The example rates per million are \$3 for input, \$0.30 for cache reads and \$15 for output. Can the team spend at most \$10?

| Cache reads per call | Each call | 1,000 calls | Fits \$10? |
| ---: | ---: | ---: | :--- |
| 0 | \$0.01350 | \$13.50 | No |
| 1,500 | \$0.00945 | \$9.45 | Yes |

With 1,500 cache reads, only 500 input tokens pay the regular rate. Under these assumptions \$10 covers 1,058 calls. The next call takes the total to \$10.00755. Cache writes, retries and taxes are not in this example.

What if the price covers a whole clip?
--------------------

A rate card quotes \$5.39 for one 10-second clip. Thirty clips cost \$161.70. Multiplying by ten again would count the duration twice. Keep a separate line for a different resolution or a reshoot.

Report the expected cost, remaining budget or shortfall, and the assumption most likely to change that answer. Label estimates clearly. Do not send a live request to check a price.

Source
--------------------

Adapted from the [Tommyapi batch pricing examples](https://github.com/Tommyapi/multi-model-video-cost-skill). The arithmetic above works with a rate card from any provider.
