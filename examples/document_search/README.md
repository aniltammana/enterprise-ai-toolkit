# Document search

Search local PDF, Markdown and text files using sentence embeddings. Results include the file path, page number, matching passage and similarity score.

From the repository root:

```sh
pip install -r examples/document_search/requirements.txt
python examples/document_search/app.py examples/document_search/sample 'How do I request a refund?'
```

The first run downloads the embedding model. Documents are processed locally. Scanned PDFs require OCR beforehand. This example rebuilds the index per query and returns passages rather than generated answers. The root toolkit provides a separate generation endpoint.
