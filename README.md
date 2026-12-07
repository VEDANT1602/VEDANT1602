# Vedant Thaker

I’m a machine learning engineer. I worked on fraud ML at CSAA and on search and recommendations at Ace Infoway. The projects here are independent experiments in those areas, along with retrieval and inference work.

One result worth a look is the fraud review queue. With room for 80 reviews, XGBoost found nine more positives using simple graph statistics than it did with learned graph embeddings on the same synthetic transactions. The [held-out comparison](https://github.com/VEDANT1602/hybrid-fraud-gnn/blob/main/results/case-study.md) includes the untrained encoder too.

For fulfillment, you can follow a single shopper’s assignments through the [grocery batching experiment](https://github.com/VEDANT1602/grocery-batch-planner). For inference, the [Tesla T4 notebook results](https://github.com/VEDANT1602/inference-systems-lab/tree/main/results/colab-t4) show the seven timing trials behind the KV-cache comparison on one attention layer.

## Research

In a single-layer attention experiment, the median CPU timing ratio fell from 4.505 to 1.271 when the reference computed only the requested output. The same cached implementation was the denominator in both comparisons. The [attention report and replication files](https://github.com/VEDANT1602/DataScienceProject/tree/master/research/attention-baselines) explain which work the reference discarded and which operations caching saved.

My [research library](https://github.com/VEDANT1602/research-library) links each paper to its PDF, citation, and the exact version of its experiments. It includes systems measurements, robotics studies and teaching examples.

## November 19 project updates

I also revisited earlier work that day. I linked the exercise videos to the pose-counting code in FormVision, which dates to February 2025. In my August 2025 spoken-digit classifier, I repaired the training commands and checked the saved model on 300 held-out recordings. [Original FormVision implementation](https://github.com/VEDANT1602/FormVision/commit/6cca5261bcc026f2716690c66a53c3795b59cc8b) · [Original audio project](https://github.com/VEDANT1602/spoken-digit-classifier/commit/f232c8b94efc8985df87815f4051f8097dd62ac8) · [November audio changes and results](https://github.com/VEDANT1602/spoken-digit-classifier/commit/7731e9c853431055c570c727b9308d4ab76c1462)

My [portfolio directory](https://github.com/VEDANT1602/DataScienceProject/blob/master/docs/repository-directory.md) includes the MovieLens recommender and the ASU used-car price report I co-authored with Divyesh Rathod and Meet Shah. [Knowledge Ledger](https://github.com/VEDANT1602/knowledge-ledger-hackathon) is my more recent work on dated sources and expired offers.

[LinkedIn](https://www.linkedin.com/in/vedant-thaker/) · [Email](mailto:vedant.thaker1602@gmail.com)
