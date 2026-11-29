from pathlib import Path
import argparse
import json
import numpy as np
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


def chunks(folder, size=180, overlap=35):
    for path in sorted(Path(folder).rglob('*')):
        if path.suffix.lower() == '.pdf':
            pages = [(i + 1, p.extract_text() or '') for i, p in enumerate(PdfReader(path).pages)]
        elif path.suffix.lower() in ('.txt', '.md'):
            pages = [(1, path.read_text(encoding='utf-8'))]
        else:
            continue
        for page, text in pages:
            words = text.split()
            for start in range(0, len(words), size - overlap):
                yield {'source': str(path), 'page': page, 'text': ' '.join(words[start:start + size])}


def search(folder, question, k=5):
    records = list(chunks(folder))
    if not records:
        return []
    model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
    vectors = model.encode([r['text'] for r in records], normalize_embeddings=True)
    query = model.encode([question], normalize_embeddings=True)[0]
    scores = vectors @ query
    return [{**records[i], 'score': float(scores[i])} for i in np.argsort(-scores)[:k]]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('folder')
    parser.add_argument('question')
    args = parser.parse_args()
    print(json.dumps(search(args.folder, args.question), indent=2))
