# Vedant Thaker

I'm a senior machine learning engineer at CSAA Insurance Group. I build fraud models and the software reviewers use to investigate a case. At Ace Infoway, I worked with customers on recommendations, demand forecasts and grocery fulfillment.

## Try a failed booking

[Open Care Call Replay](https://vedant1602.github.io/care-call-replay/#booking) and choose **Book but lose receipt**. Now switch the interview to Thursday and check the calendar. Tuesday is still booked. What should the agent tell the caller?

I built the [simulator and tests](https://github.com/VEDANT1602/care-call-replay) to check what happens when a write succeeds but the confirmation never arrives. You can try it in your browser with fictional calls.

## Three experiments I keep coming back to

- **[Fraud review](https://github.com/VEDANT1602/hybrid-fraud-gnn)**. With five reviews an hour, which cases would I put first? On day two of a public card dataset, XGBoost caught 80 frauds and logistic regression caught 67. Each had the same 120 review slots.
- **[Retail recommendations](https://github.com/VEDANT1602/fulfillment-policy-lab)**. I estimated 5.175 clicks per 1,000 impressions from ZOZOTOWN's recommendation logs. A separate randomized arm running at the same time recorded 5.111 after matching the daily traffic mix.
- **[Delivery estimates](https://github.com/VEDANT1602/dispatch-eta-lab)**. On 51,698 NYC taxi trips, XGBoost improved mean absolute error by 1.33 seconds over a pickup-zone and time median. The simpler model's upper bound covered 66 more trips.

These are my public experiments. The [portfolio](https://github.com/VEDANT1602/DataScienceProject) also covers MovieLens ranking and recovery from a damaged training checkpoint.

## Inference and evaluation

In my [attention preprint](https://doi.org/10.5281/zenodo.24375579), I changed the reference implementation and measured how much of the apparent KV-cache speedup survived. The [seven NVIDIA T4 trials](https://github.com/VEDANT1602/inference-systems-lab/tree/main/results/colab-t4) time one attention layer.

I also tested [what an extra prediction task does to recall](https://github.com/VEDANT1602/delayed-cue-recall) and [which previously solved issues a coding agent lost](https://github.com/VEDANT1602/research-library/blob/main/REPRODUCE.md).

[Research library](https://github.com/VEDANT1602/research-library) · [LinkedIn](https://www.linkedin.com/in/vedant-thaker/)
