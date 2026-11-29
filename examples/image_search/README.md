# Image search and tagging

Find photos by description using CLIP image and text embeddings. Suggested tags are ranked from a configurable vocabulary, rather than generated freely.

```sh
pip install -r examples/image_search/requirements.txt
python examples/image_search/app.py ./photos 'a crowd dancing under colorful stage lights' --tags concert portrait crowd stage outdoors
```

The first run downloads the model. Photos are processed locally and are not uploaded to a provider. Results are similarity rankings, not verified labels or probabilities. Review tags before using them in a production catalog. This prototype indexes images in memory on each run and does not modify the originals.
